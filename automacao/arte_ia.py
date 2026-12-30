"""Arte por IA local com o FLUX.2 klein 4B (Apache 2.0: uso comercial liberado, sem chave).

Diferença para o gerador antigo (DreamShaper): entende a cena de verdade e aceita IMAGENS DE REFERÊNCIA, o que mantém o
mesmo personagem de uma cena para outra e permite pedir a mesma cena em outra pose (base da animação por poses).

Uso (ambiente separado, /home/user/venv_flux2 na nuvem):
  python -m automacao.arte_ia lote.json
lote.json = [{"saida": "x.png", "prompt": "...", "w": 1344, "h": 768, "seed": 1, "refs": ["ficha.png"]}, ...]
Refs podem ser saídas anteriores do mesmo lote. Imagem que já existe é pulada.
Memória: codifica todos os textos (8 GB), solta, e só então carrega o desenhista (8 GB). Nada pesado junto."""
import gc
import json
import sys
import time
from pathlib import Path

MODELO = Path(__file__).resolve().parents[1] / "modelos_ia" / "flux2-klein"


# 2026-12-30: a nuvem às vezes entrega um processador SEM AMX/BF16 (depois de um reinício): aí o bf16 emulado fica ~10x mais lento
# (1 desenho = 20 min). Nesse caso: desenhista em int8 (VNNI, por canal), textos e VAE em float32. Escolha automática.
def _tem_bf16():
    try:
        return "amx_bf16" in Path("/proc/cpuinfo").read_text() or "avx512_bf16" in Path("/proc/cpuinfo").read_text()
    except OSError:
        return True


def _texto_f32(mod):
    """Cada Linear do leitor de texto calcula em float32 convertendo o peso na hora (o modelo inteiro em float32 não cabe)."""
    import torch
    F = torch.nn.functional

    class L32(torch.nn.Linear):
        def forward(self, x):
            return F.linear(x.float(), self.weight.float(), None if self.bias is None else self.bias.float()).to(x.dtype)
    for m in mod.modules():
        if type(m) is torch.nn.Linear:
            m.__class__ = L32


def _alvos(tr):
    import torch
    return [(n, m) for n, m in tr.named_modules() if type(m) is torch.nn.Linear and m.weight.numel() > 4e6 and "blocks" in n]


def _resto_f32(tr, fora=()):
    for m in tr.modules():
        if m not in fora:
            for q in m._parameters.values():
                if q is not None:
                    q.data = q.data.float()


def calibrar(tr, rodar, arq):
    """Uma vez só: roda um desenho pequeno em float32 e guarda o maior valor de cada canal de entrada de cada Linear."""
    import torch
    alvos = _alvos(tr)
    _resto_f32(tr, {m for _, m in alvos})
    _texto_f32(tr)
    esc = {}

    def gancho(nome):
        def f(_, entrada):
            v = entrada[0].float()
            v = (v / v.abs().amax(-1, keepdim=True).clamp(min=1e-6)).abs().flatten(0, -2).amax(0)
            esc[nome] = torch.maximum(esc[nome], v) if nome in esc else v
        return f
    hs = [m.register_forward_pre_hook(gancho(n)) for n, m in alvos]
    rodar()
    [h.remove() for h in hs]
    torch.save(esc, arq)


def _desenhista_int8(tr, esc):
    """int8 que preserva o desenho: SmoothQuant (canal forte divide a entrada e multiplica o peso) + escala por linha + 8 bits
    inteiros. O int8 padrão do PyTorch (uma escala só, 7 bits) devolvia uma mancha."""
    import torch

    class L8(torch.nn.Module):
        def __init__(self, m, c):
            super().__init__()
            c = c.clamp(min=float(c.max()) * 1e-3) ** 0.7
            w = m.weight.data.float() * c
            e = (w.abs().amax(1) / 127).clamp(min=1e-9)
            q = torch.quantize_per_channel(w, e.double(), torch.zeros(len(e), dtype=torch.long), 0, torch.qint8)
            self.p = torch.ops.quantized.linear_prepack(q, None)
            self.inv = 1 / c
            self.b = None if m.bias is None else m.bias.data.float()

        def forward(self, x):
            x = x.float() * self.inv
            r = x.abs().amax(-1, keepdim=True).clamp(min=1e-9)
            y = torch.ops.quantized.linear_dynamic(x / r, self.p, False) * r
            return y if self.b is None else y + self.b
    for nome, m in _alvos(tr):
        pai, _, filho = nome.rpartition(".")
        novo = L8(m, esc[nome])
        setattr(tr.get_submodule(pai), filho, novo)
        m.weight = None
    gc.collect()
    _resto_f32(tr)
    return tr


def gerar(lote, passos=4):
    import torch
    from diffusers import Flux2KleinPipeline
    from PIL import Image
    lote = [d for d in lote if not Path(d["saida"]).exists()]
    if not lote:
        return
    tipo = torch.bfloat16
    t0 = time.time()
    with torch.inference_mode():
        import hashlib
        guarda = Path(MODELO).parent / "flux_textos"  # texto já lido fica em disco: reinício da máquina não repete ~14 s por desenho
        guarda.mkdir(exist_ok=True)
        arqs = [guarda / (hashlib.md5(d["prompt"].encode()).hexdigest() + ".pt") for d in lote]
        falta = [i for i, a in enumerate(arqs) if not a.exists()]
        if falta:
            p = Flux2KleinPipeline.from_pretrained(MODELO, transformer=None, vae=None, torch_dtype=tipo)
            if not _tem_bf16():
                _texto_f32(p.text_encoder)
            for n in range(0, len(falta), 4):  # 4 por vez: divide o custo de converter os pesos
                g = falta[n:n + 4]
                for i, e in zip(g, p.encode_prompt(prompt=[lote[i]["prompt"] for i in g])[0]):
                    torch.save(e[None].clone(), arqs[i])
                print(f"  textos {n + len(g)}/{len(falta)} ({time.time() - t0:.0f} s)", flush=True)
            del p
            gc.collect()
        textos = [torch.load(a) for a in arqs]
        print(f"textos prontos ({time.time() - t0:.0f} s)", flush=True)
        p = Flux2KleinPipeline.from_pretrained(MODELO, text_encoder=None, tokenizer=None, torch_dtype=tipo)
        if not _tem_bf16():
            t0 = time.time()
            p.vae.to(torch.float32)
            textos = [t.float() for t in textos]
            escalas = Path(MODELO).parent / "flux_int8_escalas.pt"
            if not escalas.exists():
                calibrar(p.transformer, lambda: p(prompt_embeds=textos[0], width=512, height=512, num_inference_steps=passos,
                                                  guidance_scale=1.0, generator=torch.Generator().manual_seed(1)), escalas)
                print(f"  calibrado ({time.time() - t0:.0f} s)", flush=True)
            _desenhista_int8(p.transformer, torch.load(escalas))
            print(f"processador sem bf16: modo int8 ({time.time() - t0:.0f} s)", flush=True)
        p.set_progress_bar_config(disable=True)
        fator = 1.0 if _tem_bf16() else 0.875  # máquina lenta: imagem 12% menor = ~30% menos tempo
        tam = lambda v: round(v * fator / 16) * 16  # noqa: E731
        for d, txt in zip(lote, textos):
            t0 = time.time()
            # referência menor = bem mais rápido; 0,5 basta para manter o personagem, 1 para mudar só a pose da mesma cena
            esc = d.get("ref_escala", 0.5)
            refs = [Image.open(r).convert("RGB") for r in d.get("refs", [])]
            refs = [r.resize((round(r.width * esc / 16) * 16, round(r.height * esc / 16) * 16), Image.LANCZOS) for r in refs]
            im = p(prompt_embeds=txt, image=refs or None, width=tam(d.get("w", 1344)), height=tam(d.get("h", 768)),
                   num_inference_steps=d.get("passos", passos), guidance_scale=1.0,
                   generator=torch.Generator().manual_seed(d.get("seed", 1))).images[0]
            Path(d["saida"]).parent.mkdir(parents=True, exist_ok=True)
            im.save(d["saida"])
            print(f"{d['saida']} ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    gerar(json.loads(Path(sys.argv[1]).read_text()))
