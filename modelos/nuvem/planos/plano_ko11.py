# Nietzsche 2부 (noite_azul / tinta_noite). Cópias recoloridas do ko9 (carmim -> azul noite) para poupar animações.
E='poeira'; S='estrelas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=S,t=None: ('a',p,e,t) if t else ('a',p,e)
AZ=((8,12,30),(55,75,125),(225,230,245)); K9='coreano-nietzsche-1'
L={1:"a wooden water wheel turning by a stream in an old Korean village at night",2:"water falling on a water wheel, splashes in moonlight",
4:"a water wheel and a full moon reflected in the stream",5:"joy and sorrow drawn as two halves of a turning wheel",9:"a huge heavy stone hanging over a small figure",
10:"a figure smiling on a mountain top under the stars",11:"three lanterns on a night path",12:"a dark shadow whispering to a sleeping person in a lonely room",
13:"Latin words written in red ink on old paper",14:"a quiet room with an empty bed and a window at night",15:"a lantern on a doorstep",
17:"an alpine lake in summer with mountains",19:"a large pyramid-shaped rock on a lakeshore",20:"lightning over an alpine lake",
21:"a notebook with a single line of handwriting",22:"an old German book from 1882",23:"a shadowy demon figure entering a lonely room at night",
24:"an hourglass turning over and over",25:"a circle of moments: tears, laughter and sighs",26:"moonlight through trees and a spider on its web",
28:"a person kneeling in despair on the ground at night",29:"a figure shouting at a dark shadow",30:"a figure standing up with open arms toward a glowing sky",
31:"a radiant light from the sky over a person",32:"a giant hourglass among the stars",33:"the universe as a turning wheel of stars",
35:"a compass with its needle pointing to a heart",36:"an exhausted office worker at night repeating the same day",37:"the same day looping like a circle",
38:"a compass held in a hand under the stars",39:"a craftsman working with joy at his workbench",40:"two friends talking warmly by a lantern",
41:"a heavy weight turning into wings",42:"a huge stone on a balance scale",43:"a lantern on a doorstep",45:"a red rose growing from a cracked stone",
46:"Latin words on a glowing scroll",47:"a new year's dawn over snowy mountains",48:"a person gazing tenderly at a withered flower",
49:"hands painting the world with light",51:"a person climbing a hard path",52:"a person carrying a weight and a person embracing a tree",
53:"a person pushing away a storm",54:"a person standing calmly after a storm under a rainbow",57:"a flower blooming in a dark crack",
58:"an old Italian city street at night in 1889",59:"a carriage horse in a snowy city street at night",60:"a horse in the snow with a weeping shadow beside it",
61:"a pen lying silent on a desk",62:"an old house at dusk with one lit window",63:"dark clouds over a library",64:"torn manuscript pages rearranged by a hand",
65:"a torn flag in the mud and a book standing upright",68:"a person lying in bed recalling the day",69:"a clock with hands spinning backward",
70:"a gentle moon over a calm lake",71:"a cup of tea steaming by a window at night",73:"a water wheel turning in moonlight",
74:"a person listening to a water wheel at night",75:"a scroll under the moon",76:"a moonlit hanok village sleeping"}
T={1:["","물레방아"],17:["1881년 8월","실바플라나 호수"],21:["니체의 공책","인간과 시간의 저편, 6000피트"],22:["1882년","『즐거운 학문』"],
23:["『즐거운 학문』 341","가장 무거운 무게"],32:["첫 번째 비밀","영원회귀"],45:["두 번째 비밀","아모르 파티"],46:["『즐거운 학문』 276","운명을 사랑하라"],
58:["1889년 1월","토리노"],62:["1900년","바이마르"],75:["다음 편","논어, 어른의 품격"]}
EF={20:C,53:C,59:N,60:N,47:N,5:E,13:E,22:E,46:E,61:X,64:E}
V_DE='projetos/coreano-acervo-videos'
V={3:[9,1],6:[102,1],18:[86,2],27:[104,1],34:[105,1],44:[41,2],50:[100,2],56:[98,2],66:[67,2],67:[41,12],72:[64,2]}
CP={7:(K9,11,AZ),8:(K9,5,AZ),16:(K9,17,AZ),55:(K9,25,AZ)}
P={k:A(L.get(k,"a moonlit mountain village"),EF.get(k,S),T.get(k)) for k in range(1,77)}
