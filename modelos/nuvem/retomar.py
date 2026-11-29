"""retomar.py [--rodar]: depois que a máquina da nuvem reinicia (ela reinicia quando a sessão fica parada e mata tudo
que rodava em segundo plano), olha o estado de cada projeto e diz, ou relança com --rodar, só o que falta.

Etapas por projeto (pastas em projetos/ com roteiro.json e campo "canal"):
  voz -> transcrever + alinhar -> animações -> editar.
Projeto entregue tem o arquivo `entregue.txt` (marcar com `retomar.py --entregue <pasta>` depois do SendUserFile).
Com --rodar: uma fila de animação para todos (Pollinations + Horde), e UMA cadeia em série para o que pesa
(narração, transcrição, edição: memória de 15 GB, uma coisa pesada por vez). Logs em logs_retomar/.
"""
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PROJ = RAIZ / "projetos"
LOGS = RAIZ / "logs_retomar"
VOZ = {"imperios": ("imperios", "es"), "le-disciple": ("le-disciple", "fr")}


def estado(p):
    try:
        r = json.loads((p / "roteiro.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    canal = r.get("canal")
    if canal not in VOZ or (p / "entregue.txt").exists():
        return None
    if not (p / "narracao_usuario.mp3").exists():
        return "voz", canal
    if not (p / "palavras.json").exists() or not any("tempos" in c for c in r["cenas"]):
        return "transcrever", canal
    faltam = [c["id"] for c in r["cenas"] if c.get("visual") == "animacao" and not (
        c.get("visual_arquivo") or (p / "visuais" / f"cena_{int(c['id']):03d}.jpg").exists())]
    if faltam:
        return "animar", canal
    if not (p / "meta.json").exists():
        return "falta meta.json (escrever à mão)", canal
    titulo_txt = [f for f in p.glob("*.txt") if f.name not in ("para_gravar.txt", "roteiro_completo.txt",
                                                                 "descricao_youtube.txt", "entregue.txt")]
    if not titulo_txt:
        return "editar", canal
    return "pronto: conferir e entregar", canal


def comandos(nome, etapa, canal):
    voz, lingua = VOZ[canal]
    pasta = f"projetos/{nome}"
    reg = f"python3 modelos/nuvem/registrar.py {pasta}"
    editar = (f"{reg} && python3 modelos/nuvem/conferir_avisos.py {pasta} --apagar && "
              f"python3 modelos/nuvem/fotos_soltas.py {pasta} && python3 modelos/nuvem/aplicar_meta.py {pasta} && "
              f"python3 modelos/doc_voz.py {pasta} editar")
    trans = (f"python3 -m automacao.transcrever {pasta}/narracao_usuario.mp3 {pasta}/palavras.json {lingua} && "
             f"python3 modelos/doc_voz.py {pasta} alinhar && python3 modelos/nuvem/conferir_narracao.py {pasta}")
    if etapa == "voz":
        return [f"python3 main.py voz {voz} {pasta}/para_gravar.txt", trans]
    if etapa == "transcrever":
        return [trans]
    if etapa in ("animar", "editar"):
        return [editar]  # a cadeia espera as animações (ver abaixo)
    return []


def main():
    if "--entregue" in sys.argv:
        for a in sys.argv[sys.argv.index("--entregue") + 1:]:
            (RAIZ / a / "entregue.txt").write_text("entregue\n")
            print("marcado:", a)
        return
    pend = []
    for p in sorted(PROJ.iterdir()):
        e = estado(p) if p.is_dir() else None
        if e:
            pend.append((p.name, *e))
            print(f"{p.name:32} {e[0]}")
    if "--rodar" not in sys.argv or not pend:
        return
    LOGS.mkdir(exist_ok=True)
    animar = [f"projetos/{n}" for n, et, _ in pend if et in ("voz", "transcrever", "animar")]
    if animar:
        subprocess.Popen(f"nohup python3 -m automacao.fila_animacoes {' '.join(animar)} > {LOGS}/fila.log 2>&1 &",
                         shell=True, cwd=RAIZ)
    passos = []
    for n, et, canal in pend:  # primeiro tudo que é narração/transcrição, depois as edições
        if et in ("voz", "transcrever"):
            passos += [(n, c) for c in comandos(n, et, canal)]
    for n, et, canal in pend:
        if et in ("voz", "transcrever", "animar", "editar"):
            espera = (f"until python3 modelos/nuvem/faltam.py projetos/{n} | grep -q ' 0 \\[\\]'; do "
                      f"python3 modelos/nuvem/registrar.py projetos/{n} >/dev/null; sleep 60; done")
            passos.append((n, espera + " && " + comandos(n, "editar", canal)[0]))
    script = "\n".join(f"( {c} ) >> {LOGS}/{n}.log 2>&1" for n, c in passos)
    (LOGS / "cadeia.sh").write_text("cd " + str(RAIZ) + "\n" + script + "\n")
    subprocess.Popen(f"nohup bash {LOGS}/cadeia.sh > {LOGS}/cadeia.log 2>&1 &", shell=True, cwd=RAIZ)
    print(f"relançado: fila de animação ({len(animar)} pastas) e cadeia de {len(passos)} passos; logs em {LOGS}")


if __name__ == "__main__":
    main()
