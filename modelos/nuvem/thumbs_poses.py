"""Thumbs do Disciple com as POSES NOVAS do dono (pedido de 2026-11-29: não usar mais ref_1..8).
Uso: thumbs_poses.py  (edita a lista abaixo). Poses em biblioteca/disciple/referencias/poses/gradeN_MM.jpg."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(sys.path[0])
from automacao import thumb_impacto as t
P = 'biblioteca/disciple/referencias/poses/'; F = 'biblioteca/disciple/fundos/'
LISTA = [
 ('projetos/disciple-nietzsche/thumb_disciple_1.jpg', 'grade1_02', "~ET SI TOUT\nREVENAIT ?", 'NIETZSCHE', 'esquerda', 'fundo_1', 'imperial'),
 ('projetos/disciple-nietzsche/thumb_disciple_2.jpg', 'grade1_04', 'AMOR\nFATI', 'NIETZSCHE', 'esquerda', 'fundo_2', 'sangue'),
 ('projetos/disciple-nietzsche/thumb_disciple_3.jpg', 'grade3_09', "~DEVIENS CE\nQUE TU ES", 'NIETZSCHE', 'esquerda', 'fundo_3', 'bronze'),
 ('projetos/disciple-sun-tzu/thumb_disciple_1.jpg', 'grade2_01', "~VAINCRE\nSANS COMBATTRE", 'SUN TZU', 'esquerda', 'agora_1', 'sangue'),
 ('projetos/disciple-sun-tzu/thumb_disciple_2.jpg', 'grade3_03', "SOIS\nCOMME L'EAU", 'SUN TZU', 'esquerda', 'rio_2', 'gelo'),
 ('projetos/disciple-sun-tzu/thumb_disciple_3.jpg', 'grade1_06', "~CONNAIS-TOI\nTOI-MÊME", "L'ART DE LA GUERRE", 'esquerda', 'fundo_1', 'bronze'),
 ('projetos/disciple-lao-tseu/thumb_disciple_1.jpg', 'grade3_12', "~LA FORCE\nDE L'EAU", 'LAO TSEU', 'esquerda', 'rio_1', 'gelo'),
 ('projetos/disciple-lao-tseu/thumb_disciple_2.jpg', 'grade2_12', 'NE FORCE\nPLUS RIEN', 'LAO TSEU', 'esquerda', 'fundo_2', 'imperial'),
 ('projetos/disciple-lao-tseu/thumb_disciple_3.jpg', 'grade1_10', 'LE NON-\nAGIR', 'TAO TE KING', 'esquerda', 'fundo_3', 'classico'),

 ('projetos/disciple-rilke/thumb_disciple_1.jpg', 'grade1_07', '~VIVEZ LES\nQUESTIONS', 'RILKE', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-rilke/thumb_disciple_2.jpg', 'grade2_02', 'DOIS-JE ?', 'RILKE', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-rilke/thumb_disciple_3.jpg', 'grade1_11', '~VOTRE TRISTESSE\nVOUS CHANGE', 'RILKE', None, 'fundo_3', 'gelo'),

 ('projetos/disciple-gratitude/thumb_disciple_1.jpg', 'grade1_08', '~TOUT EST\nPRÊTÉ', 'SÉNÈQUE', None, 'rio_1', 'imperial'),
 ('projetos/disciple-gratitude/thumb_disciple_2.jpg', 'grade3_10', 'DITES\nMERCI', 'MARC AURÈLE', None, 'fundo_1', 'bronze'),
 ('projetos/disciple-gratitude/thumb_disciple_3.jpg', 'grade4_03', '~TROIS MERCIS\nPAR JOUR', 'MÉDITATION', None, 'fundo_2', 'gelo'),

 ('projetos/disciple-petit-prince/thumb_disciple_1.jpg', 'grade3_05', "~L'ESSENTIEL EST\nINVISIBLE", 'SAINT-EXUPÉRY', None, 'fundo_3', 'imperial'),
 ('projetos/disciple-petit-prince/thumb_disciple_2.jpg', 'grade2_08', 'QUI EST\nTA ROSE ?', 'LE PETIT PRINCE', None, 'agora_2', 'sangue'),
 ('projetos/disciple-petit-prince/thumb_disciple_3.jpg', 'grade4_11', '~TU AS\nOUBLIÉ', 'LE PETIT PRINCE', None, 'fundo_1', 'gelo'),

 ('projetos/disciple-socrate/thumb_disciple_1.jpg', 'grade1_12', "~JE NE SAIS\nRIEN", 'SOCRATE', None, 'agora_1', 'imperial'),
 ('projetos/disciple-socrate/thumb_disciple_2.jpg', 'grade2_06', 'CONNAIS-\nTOI', 'SOCRATE', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-socrate/thumb_disciple_3.jpg', 'grade3_01', "~UNE VIE\nSANS EXAMEN", 'SOCRATE', None, 'fundo_3', 'gelo'),

 ('projetos/disciple-camus/thumb_disciple_1.jpg', 'grade3_02', "~SISYPHE\nHEUREUX ?", 'CAMUS', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-camus/thumb_disciple_2.jpg', 'grade1_05', "~LE SILENCE\nDU MONDE", 'CAMUS', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-camus/thumb_disciple_3.jpg', 'grade4_12', "L'ABSURDE", 'CAMUS', None, 'fundo_3', 'sangue'),

 ('projetos/disciple-candide/thumb_disciple_1.jpg', 'grade2_05', "~LE MEILLEUR\nDES MONDES ?", 'VOLTAIRE', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-candide/thumb_disciple_2.jpg', 'grade2_10', "~CULTIVEZ\nVOTRE JARDIN", 'CANDIDE', None, 'agora_2', 'bronze'),
 ('projetos/disciple-candide/thumb_disciple_3.jpg', 'grade4_07', "~TOUT EST\nAU MIEUX ?", 'VOLTAIRE', None, 'fundo_2', 'gelo'),

 ('projetos/disciple-walden/thumb_disciple_1.jpg', 'grade4_04', "~VIVRE\nDÉLIBÉRÉMENT", 'THOREAU', None, 'rio_1', 'imperial'),
 ('projetos/disciple-walden/thumb_disciple_2.jpg', 'grade3_11', 'SIMPLI-\nFIEZ', 'THOREAU', None, 'rio_2', 'gelo'),
 ('projetos/disciple-walden/thumb_disciple_3.jpg', 'grade4_09', "~LE VRAI PRIX\nDES CHOSES", 'WALDEN', None, 'fundo_3', 'bronze'),
 ('projetos/disciple-montaigne/thumb_disciple_1.jpg', 'grade1_03', "QUE\nSAIS-JE ?", 'MONTAIGNE', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-montaigne/thumb_disciple_2.jpg', 'grade4_02', "~QUAND JE DANSE,\nJE DANSE", 'MONTAIGNE', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-montaigne/thumb_disciple_3.jpg', 'grade3_06', "~VIVRE\nÀ PROPOS", 'LES ESSAIS', None, 'agora_1', 'gelo'),
 ('projetos/disciple-epictete/thumb_disciple_1.jpg', 'grade1_09', "~CE QUI DÉPEND\nDE NOUS", 'ÉPICTÈTE', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-epictete/thumb_disciple_2.jpg', 'grade4_08', "LIBRE", 'ÉPICTÈTE', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-epictete/thumb_disciple_3.jpg', 'grade2_07', "~LA LAMPE\nVOLÉE", 'LE MANUEL', None, 'fundo_3', 'gelo'),
 ('projetos/disciple-boece/thumb_disciple_1.jpg', 'grade2_09', "~LA ROUE DE\nLA FORTUNE", 'BOÈCE', None, 'fundo_3', 'imperial'),
 ('projetos/disciple-boece/thumb_disciple_2.jpg', 'grade3_07', "~TOUT PERDRE\nSAUF SOI", 'BOÈCE', None, 'fundo_1', 'gelo'),
 ('projetos/disciple-boece/thumb_disciple_3.jpg', 'grade4_06', "CONSOLATION", 'BOÈCE', None, 'agora_2', 'bronze'),
 ('projetos/disciple-spinoza/thumb_disciple_1.jpg', 'grade4_05', "LA JOIE", 'SPINOZA', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-spinoza/thumb_disciple_2.jpg', 'grade4_01', "~ÊTES-VOUS\nVRAIMENT LIBRE ?", 'SPINOZA', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-spinoza/thumb_disciple_3.jpg', 'grade2_04', "~DIEU OU\nLA NATURE", "L'ÉTHIQUE", None, 'fundo_3', 'bronze'),
 ('projetos/disciple-caverne/thumb_disciple_1.jpg', 'grade2_03', "~SORTIR DE\nLA CAVERNE", 'PLATON', None, 'agora_1', 'imperial'),
 ('projetos/disciple-caverne/thumb_disciple_2.jpg', 'grade2_11', "~ILS NOUS\nRESSEMBLENT", 'PLATON', None, 'fundo_2', 'sangue'),
 ('projetos/disciple-caverne/thumb_disciple_3.jpg', 'grade1_01', "LES OMBRES", 'LA RÉPUBLIQUE', None, 'agora_2', 'gelo'),
 ('projetos/disciple-schopenhauer/thumb_disciple_1.jpg', 'grade3_04', "~SOUFFRANCE\nOU ENNUI ?", 'SCHOPENHAUER', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-schopenhauer/thumb_disciple_2.jpg', 'grade3_08', "~CE QUE\nVOUS ÊTES", 'SCHOPENHAUER', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-schopenhauer/thumb_disciple_3.jpg', 'grade4_10', "~LE PENDULE\nDU BONHEUR", 'SCHOPENHAUER', None, 'fundo_3', 'gelo'),
 ('projetos/disciple-pascal/thumb_disciple_1.jpg', 'grade1_03', "~RESTEZ DANS\nVOTRE CHAMBRE", 'PASCAL', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-pascal/thumb_disciple_2.jpg', 'grade2_09', "~UN ROSEAU\nPENSANT", 'PASCAL', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-pascal/thumb_disciple_3.jpg', 'grade4_08', "~LE CŒUR A\nSES RAISONS", 'PASCAL', None, 'fundo_3', 'sangue'),
 ('projetos/disciple-colere/thumb_disciple_1.jpg', 'grade1_09', "~NE RÉPONDEZ\nPAS TOUT DE SUITE", 'SÉNÈQUE', None, 'fundo_1', 'sangue'),
 ('projetos/disciple-colere/thumb_disciple_2.jpg', 'grade2_11', "~UNE COURTE\nFOLIE", 'SÉNÈQUE', None, 'fundo_2', 'fogo'),
 ('projetos/disciple-colere/thumb_disciple_3.jpg', 'grade3_11', "~L'EXAMEN\nDU SOIR", 'SÉNÈQUE', None, 'fundo_3', 'gelo'),
 ('projetos/disciple-descartes/thumb_disciple_1.jpg', 'grade1_06', "~JE PENSE,\nDONC JE SUIS", 'DESCARTES', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-descartes/thumb_disciple_2.jpg', 'grade3_12', "~DOUTEZ\nDE TOUT", 'DESCARTES', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-descartes/thumb_disciple_3.jpg', 'grade2_12', "~PERDU DANS\nLA FORÊT ?", 'DESCARTES', None, 'fundo_3', 'bronze'),
    ('projetos/disciple-heraclite/thumb_disciple_1.jpg', 'grade4_03', "~TOUT\nS'ÉCOULE", 'HÉRACLITE', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-heraclite/thumb_disciple_2.jpg', 'grade1_11', "~JAMAIS DEUX FOIS\nLE MÊME FLEUVE", 'HÉRACLITE', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-heraclite/thumb_disciple_3.jpg', 'grade3_02', "~VOTRE CARACTÈRE\nEST VOTRE DESTIN", 'HÉRACLITE', None, 'fundo_3', 'fogo'),
 ('projetos/disciple-aristote/thumb_disciple_1.jpg', 'grade2_07', "~LE JUSTE\nMILIEU", 'ARISTOTE', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-aristote/thumb_disciple_2.jpg', 'grade4_12', "~UNE HIRONDELLE\nNE SUFFIT PAS", 'ARISTOTE', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-aristote/thumb_disciple_3.jpg', 'grade1_05', "~3 SORTES\nD'AMIS", 'ARISTOTE', None, 'fundo_3', 'bronze'),
    ('projetos/disciple-confucius/thumb_disciple_1.jpg', 'grade3_05', "~LA RÈGLE\nD'OR", 'CONFUCIUS', None, 'fundo_1', 'imperial'),
 ('projetos/disciple-confucius/thumb_disciple_2.jpg', 'grade2_01', "~QUELQU'UN\nEST BLESSÉ ?", 'CONFUCIUS', None, 'fundo_2', 'fogo'),
 ('projetos/disciple-confucius/thumb_disciple_3.jpg', 'grade4_09', "~L'HOMME\nDE BIEN", 'CONFUCIUS', None, 'fundo_3', 'bronze'),
 ('projetos/disciple-banquet/thumb_disciple_1.jpg', 'grade1_08', "~L'ÂME\nSŒUR ?", 'PLATON', None, 'fundo_1', 'sangue'),
 ('projetos/disciple-banquet/thumb_disciple_2.jpg', 'grade3_10', "~COUPÉS\nEN DEUX", 'LE BANQUET', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-banquet/thumb_disciple_3.jpg', 'grade2_06', "~L'AMOUR\nPLATONIQUE", 'PLATON', None, 'fundo_3', 'imperial'),
    ('projetos/disciple-hypatie/thumb_disciple_1.jpg', 'grade1_04', "~TUÉE POUR\nSES IDÉES ?", 'HYPATIE', None, 'fundo_1', 'sangue'),
 ('projetos/disciple-hypatie/thumb_disciple_2.jpg', 'grade3_07', "~LA FORCE\nD'UNE RUMEUR", 'HYPATIE', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-hypatie/thumb_disciple_3.jpg', 'grade4_02', "~LA LÉGENDE\nET LA VÉRITÉ", 'ALEXANDRIE', None, 'fundo_3', 'bronze'),
 ('projetos/disciple-prince/thumb_disciple_1.jpg', 'grade2_09', "~CRAINT\nOU AIMÉ ?", 'MACHIAVEL', None, 'fundo_1', 'sangue'),
 ('projetos/disciple-prince/thumb_disciple_2.jpg', 'grade1_01', "~LE RENARD\nET LE LION", 'MACHIAVEL', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-prince/thumb_disciple_3.jpg', 'grade1_03', "~LE LIVRE\nINTERDIT", 'LE PRINCE', None, 'fundo_3', 'gelo'),
 ('projetos/disciple-kierkegaard/thumb_disciple_1.jpg', 'grade4_12', "~L'ANGOISSE\nUN VERTIGE ?", 'KIERKEGAARD', None, 'fundo_1', 'gelo'),
 ('projetos/disciple-kierkegaard/thumb_disciple_2.jpg', 'grade3_08', "~OSEZ\nCHOISIR", 'KIERKEGAARD', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-kierkegaard/thumb_disciple_3.jpg', 'grade1_10', "~POURQUOI\nIL L'A QUITTÉE ?", 'REGINE OLSEN', None, 'fundo_3', 'sangue'),
 ('projetos/disciple-odyssee/thumb_disciple_1.jpg', 'grade2_03', "~IL A DIT NON\nAUX DIEUX", 'ULYSSE', None, 'fundo_1', 'bronze'),
 ('projetos/disciple-odyssee/thumb_disciple_2.jpg', 'grade3_09', "~ATTACHEZ-VOUS\nAU MÂT", "L'ODYSSÉE", None, 'fundo_2', 'gelo'),
 ('projetos/disciple-odyssee/thumb_disciple_3.jpg', 'grade1_12', "~QUELLE EST\nVOTRE ITHAQUE ?", 'HOMÈRE', None, 'fundo_3', 'sangue'),
 ('projetos/disciple-kant/thumb_disciple_1.jpg', 'grade4_08', "~OSE\nPENSER !", 'KANT', None, 'fundo_1', 'bronze'),
 ('projetos/disciple-kant/thumb_disciple_2.jpg', 'grade1_05', "~LE CIEL\nÉTOILÉ", 'KANT', None, 'fundo_2', 'gelo'),
 ('projetos/disciple-kant/thumb_disciple_3.jpg', 'grade4_05', "~RESTEZ-VOUS\nMINEUR ?", 'SAPERE AUDE', None, 'fundo_3', 'sangue'),
 ('projetos/disciple-boetie/thumb_disciple_1.jpg', 'grade2_10', "~POURQUOI\nOBÉISSONS-NOUS ?", 'LA BOÉTIE', None, 'fundo_1', 'sangue'),
 ('projetos/disciple-boetie/thumb_disciple_2.jpg', 'grade4_04', "~NE SERVEZ\nPLUS", 'LA BOÉTIE', None, 'fundo_2', 'bronze'),
 ('projetos/disciple-boetie/thumb_disciple_3.jpg', 'grade2_12', "~IL AVAIT\n18 ANS", 'SERVITUDE VOLONTAIRE', None, 'fundo_3', 'gelo'),
]
for dest, pose, pal, autor, lado, fundo, estilo in LISTA:
    if len(sys.argv) > 1 and not any(a in dest for a in sys.argv[1:]):
        continue
    t.disciple_pose(dest, P + pose + '.jpg', pal, autor, lado, F + fundo + '.jpg', estilo=estilo)
    print('ok', dest, flush=True)
