"""Confere um storyboard sem abrir o navegador: cenas curtas/longas e eventos cuja fala não foi achada.
Uso: python modelos/nuvem/conferir_ev.py projetos/<pasta>"""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from automacao.motion import render as r
r._quadro_arte=r._recorte=lambda p,q:q
P=Path(sys.argv[1]);d,sb,t=r.montar_dados(P)
for i,(c,s) in enumerate(zip(d['cenas'],sb['cenas'])):
    du=c['t1']-c['t0'];f=[k for k in s.get('ev',{}) if k not in c['ev']];g=[(k,round(v,1)) for k,v in c['ev'].items() if v<-.35 or v>du-.25]
    ts=[0]+sorted(min(max(v,0),du) for v in c['ev'].values())+[du];vazio=max(b-a for a,b in zip(ts,ts[1:]))
    if du<2 or du>9 or f or g or vazio>5.5:print(f"{i:3d} {c['modelo']:<11} {c['t0']:6.1f} dur {du:4.1f} sem novidade {vazio:.1f} | {s.get('ate')}",('SEM EV '+str(f)) if f else '',g or '')
print(len(sb['cenas']),'cenas',round(d['cenas'][-1]['t1'],1),'s; média',round(d['cenas'][-1]['t1']/len(sb['cenas']),1))
