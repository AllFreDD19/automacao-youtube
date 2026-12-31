import json,subprocess
A='../psico-esquecimento/';W=json.load(open(A+'narracao_usuario_palavras.json'))
S=[(390.95,403.3),(409.75,413.3),(414.95,434.75),(435.5,445.45),(451.5,456.4)];G=.35
f='';o=[];t=0
for i,(a,b) in enumerate(S):
    f+=f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-.06:.3f}:d=0.06,apad=pad_dur={G}[a{i}];"
    o+=[dict(w,s=round(w['s']-a+t,3),e=round(w['e']-a+t,3)) for w in W if a-.02<=w['s']<b-.05]
    t+=b-a+G
f+=''.join(f'[a{i}]' for i in range(len(S)))+f'concat=n={len(S)}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i',A+'narracao_usuario.mp3','-filter_complex',f,'-map','[o]','-b:a','192k','narracao_usuario.mp3'],check=True)
json.dump(o,open('narracao_usuario_palavras.json','w'));print(t,' '.join(w['w'] for w in o))
