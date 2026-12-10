"""Alinha as cenas pela narração em blocos (canal coreano), SEM Whisper: narracao.narrar_texto grava
<narracao>_blocos.json com o início e o fim de cada parágrafo; cada cena sabe o seu "bloco" (prep_ko.py).
Dentro de um parágrafo com várias cenas, o tempo é dividido pelo número de caracteres. Pausas entre parágrafos e
respiros [쉼 N] ficam com a cena anterior (a imagem segura enquanto a música respira).
Uso: alinhar_blocos.py <pasta>      (~10 s; o Whisper levava ~20 min por vídeo)"""
import json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, '/home/user/automacao-youtube')
from automacao import config, narracao

pasta = Path(sys.argv[1])
r = json.load(open(pasta / 'roteiro.json', encoding='utf-8'))
audio = pasta / 'narracao_usuario.mp3'
mapa = {b['bloco']: b for b in json.load(open(pasta / 'narracao_usuario_blocos.json', encoding='utf-8'))}
total = narracao.duracao_audio(audio)
peso = lambda x: max(1, len(re.sub(r'\s', '', x)))
inicios, falas = [], []
por_bloco = {}
for c in r['cenas']:
    por_bloco.setdefault(c['bloco'], []).append(c)
for b, cenas in por_bloco.items():
    ini, fim = mapa[b]['ini'], mapa[b]['fim']
    soma, acc = sum(peso(c['narracao']) for c in cenas), 0
    for c in cenas:
        c['_ini'] = ini + (fim - ini) * acc / soma
        acc += peso(c['narracao'])
        c['_fim_fala'] = ini + (fim - ini) * acc / soma
cenas = r['cenas']
cenas[0]['_ini'] = 0.0
(pasta / 'audio').mkdir(exist_ok=True)
inteiro = pasta / 'audio' / '_narracao_inteira.wav'
subprocess.run([config.ffmpeg(), '-y', '-v', 'error', '-i', str(audio), '-ac', '1', '-ar', '48000', '-c:a', 'pcm_s16le',
                str(inteiro)], check=True)
for i, c in enumerate(cenas):
    a = c['_ini']
    b = cenas[i + 1]['_ini'] if i + 1 < len(cenas) else total
    destino = pasta / 'audio' / f"cena_{c['id']:03d}.wav"
    subprocess.run([config.ffmpeg(), '-y', '-v', 'error', '-ss', f'{a:.3f}', '-i', str(inteiro), '-t', f'{b - a:.3f}',
                    '-ac', '1', '-ar', '48000', '-c:a', 'pcm_s16le', str(destino)], check=True)
    c['audio'] = str(destino.relative_to(pasta))
    c['duracao'] = round(narracao.duracao_audio(destino), 3)
    palavras = c['narracao'].split()
    s0, s1 = c['_ini'] if i else mapa[c['bloco']]['ini'], c['_fim_fala']
    soma, acc, tempos = sum(peso(w) for w in palavras), 0, []
    for w in palavras:
        t0 = s0 + (s1 - s0) * acc / soma
        acc += peso(w)
        tempos.append([round(t0, 2), round(s0 + (s1 - s0) * acc / soma, 2)])
    c['tempos'] = tempos
    for k in ('_ini', '_fim_fala'):
        c.pop(k, None)
inteiro.unlink(missing_ok=True)
json.dump(r, open(pasta / 'roteiro.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"gravação {total:.1f}s | soma das cenas {sum(c['duracao'] for c in cenas):.1f}s | {len(cenas)} cenas")
