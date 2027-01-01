"""Encurta os silêncios longos da narração (corta o meio do silêncio) e corrige o tempo das palavras. Guarda os originais em voz_original/.
Uso: python modelos/nuvem/encurtar_silencios.py projetos/<pasta> [maior=1.5] [fica=1.2] [teto]   (silêncios acima do teto são de propósito: ficam)"""
import json,shutil,subprocess,sys
from pathlib import Path
p=Path(sys.argv[1]);maior=float((sys.argv+[1.5])[2]) if len(sys.argv)>2 else 1.5;fica=float(sys.argv[3]) if len(sys.argv)>3 else 1.2
teto=float(sys.argv[4]) if len(sys.argv)>4 else 99
mp3=p/'narracao_usuario.mp3';js=p/'narracao_usuario_palavras.json';g=p/'voz_original'
g.mkdir(exist_ok=True)
for a in(mp3,js):
    if not(g/a.name).exists():shutil.copy(a,g/a.name)
w=json.load(open(g/js.name));cortes=[]
for a,b in zip(w,w[1:]):
    v=b['s']-a['e']
    if maior<v<teto:
        m=(a['e']+b['s'])/2;d=(v-fica)/2;cortes.append((m-d,m+d))
if not cortes:sys.exit('nenhum silencio longo')
ini=[0]+[c[1] for c in cortes];fim=[c[0] for c in cortes]+[None]
f=';'.join(f"[0:a]atrim=start={a:.3f}"+(f":end={b:.3f}" if b else '')+f",asetpts=PTS-STARTPTS,afade=t=in:d=0.01[s{i}]" for i,(a,b) in enumerate(zip(ini,fim)))
f+=';'+''.join(f'[s{i}]' for i in range(len(ini)))+f'concat=n={len(ini)}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-y','-v','error','-i',str(g/mp3.name),'-filter_complex',f,'-map','[o]','-b:a','192k',str(mp3)],check=True)
for x in w:
    t=sum(b-a for a,b in cortes if b<=x['s']+.01);x['s']=round(x['s']-t,3);x['e']=round(x['e']-t,3)
json.dump(w,open(js,'w'))
print(len(cortes),'silencios encurtados;',round(sum(b-a for a,b in cortes),1),'s a menos')
