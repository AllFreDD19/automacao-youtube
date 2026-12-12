A=lambda p,e='poeira',t=None: ('a',p,e,t) if t else ('a',p,e)
P={k:A("x") for k in range(1,10)}
P[2]=A("an ancient Greek market in Athens with stalls of fabrics, jewels and painted vases")
P[3]=A("merchants showing precious goods at an ancient Athenian market")
P[4]=A("bare feet and a simple worn cloak beside a stall of an ancient Greek market")
FI='projetos/coreano-acervo-filosofos'
M={1:(71,FI),5:(68,FI),6:(79,FI),7:(70,FI),8:(72,FI),9:(73,FI)}
