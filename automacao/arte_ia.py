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
            for n, i in enumerate(falta):
                torch.save(p.encode_prompt(prompt=lote[i]["prompt"])[0].clone(), arqs[i])
                print(f"  texto {n + 1}/{len(falta)} ({time.time() - t0:.0f} s)", flush=True)
            del p
            gc.collect()
        textos = [torch.load(a) for a in arqs]
        print(f"textos prontos ({time.time() - t0:.0f} s)", flush=True)
        p = Flux2KleinPipeline.from_pretrained(MODELO, text_encoder=None, tokenizer=None, torch_dtype=tipo)
        p.set_progress_bar_config(disable=True)
        for d, txt in zip(lote, textos):
            t0 = time.time()
            # referência menor = bem mais rápido; 0,5 basta para manter o personagem, 1 para mudar só a pose da mesma cena
            esc = d.get("ref_escala", 0.5)
            refs = [Image.open(r).convert("RGB") for r in d.get("refs", [])]
            refs = [r.resize((round(r.width * esc / 16) * 16, round(r.height * esc / 16) * 16), Image.LANCZOS) for r in refs]
            im = p(prompt_embeds=txt, image=refs or None, width=d.get("w", 1344), height=d.get("h", 768),
                   num_inference_steps=d.get("passos", passos), guidance_scale=1.0,
                   generator=torch.Generator().manual_seed(d.get("seed", 1))).images[0]
            Path(d["saida"]).parent.mkdir(parents=True, exist_ok=True)
            im.save(d["saida"])
            print(f"{d['saida']} ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    gerar(json.loads(Path(sys.argv[1]).read_text()))
