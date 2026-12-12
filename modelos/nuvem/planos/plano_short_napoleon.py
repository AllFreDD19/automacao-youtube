A=lambda p,e='poeira',t=None: ('a',p,e,t) if t else ('a',p,e)
P={k:A("x") for k in range(1,9)}
P[3]=A("an old French measuring ruler beside an English ruler, different inches")
P[4]=A("an old notebook with measurements written in ink by candlelight")
M={1:(1,'proprio'),2:(7,'proprio'),5:(27,'proprio'),6:(24,'proprio'),7:(35,'proprio'),8:(42,'proprio')}
