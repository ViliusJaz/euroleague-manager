"""Hand-kept facts and judgements. Money is thousand euros NET per season unless said otherwise.
BN = reported by BasketNews (articles May-Dec 2026)."""
USD=.862
SAL=dict(l.rsplit(' ',1) for l in '''vasilije micic 5600
nigel hayes davis 5000
kendrick nunn 4500
guerschon yabusele 4000
sasha vezenkov 3700
elijah bryant 3500
sylvain francisco 3500
mike james 2900
jean montero 2800
mathias lessort 2800
evan fournier 2700
marko guduric 2700
dzanan musa 2700
shane larkin 2600
juancho hernangomez 2500
jonas valanciunas 2500
codi miller mcintyre 2330
nikola milutinov 2200
donta hall 1200
daniel theis 1900
yam madar 1725
iffe lundberg 1550
jaylen hoard 1550
bonzie colson 1290
oshae brissett 1290
keaton wallace 1035
tj leaf 950
roman sorkin 950
jimmy clark 862
john dibartolomeo 517
gur lavy 517
gur lavi 517
armando bacot 431
will rayman 345
amit ebo 190
nadir hifi 1100
frank ntilikina 600
jared rhoden 500
tj warren 500
alize johnson 405
mouhamed faye 400
tyson etienne 400
allan dokossi 160
joel bolomboy 800
patty mills 800
both gach 500
myles cale 425
nate sestina 425
jae crowder 250
hugo besson 200
tyrese samuel 200
trey woodbury 178
tyson walker 178
armoni brooks 2000
moustapha fall 1600
thomas walkup 2750
tamir blatt 1300
dan oturu 1900
nigel williams goss 1300
johnathan motley 1300
andreas obst 1500
kevin punter 2000
jaime pradilla 1900
trent frazier 900'''.split('\n'))
SAL={k:int(v) for k,v in SAL.items()}
BUYOUT={'azuolas tubelis':400,'kameron taylor':1500}
COACHSAL={'zeljko obradovic':4000,'georgios bartzokas':2000,'oded kattash':870,'tony parker':250,'maxime lefevre':200,'frederic fauthoux':160,'guillaume vizade':130,'julien mahe':130}
# total budget, net player payroll (M EUR), source
MONEY={'E-PAN':(57.5,34,'BN'),'E-HTA':(70,29,'BN'),'E-MAD':(67.2,23,'BN'),'E-OLY':(0,22,'BN'),'E-BAR':(45,18,'BN'),'E-ULK':(44,17,'BN'),'E-TEL':(0,15.5,'BN'),'E-PAM':(48,14,'BN'),'E-ZAL':(28.8,12,'BN'),'E-BES':(30,9.5,'BN'),'E-PRS':(30.86,8.18,'BN'),'E-ASV':(24.78,7.88,'BN'),'E-MIL':(40,13.5,'BN budget, payroll est.'),'E-VIR':(25,9,'BN budget, payroll est.'),'E-RED':(29.5,12,'BN budget, payroll est.'),'E-IST':(0,18.5,'BN 2025-26'),'E-DUB':(0,20.5,'BN projection'),'E-MUN':(48.4,9.5,'BN 2025-26'),'E-PAR':(27,13,'BN 2025-26 budget, payroll est.'),'E-BAS':(0,8.5,'est.'),
'U-BOU':(8.16,2.334,'BN'),'B-SIG':(7.7,1.956,'BN'),'U-LEM':(7.39,2.068,'BN'),'B-CHO':(6.75,1.738,'BN'),'B-NTR':(6.46,1.933,'BN'),'B-VILN':(10.5,3.2,'BN')}
LNB={'Élan Chalon':(7.34,1.893),'Limoges CSP':(7.18,2.1),'SLUC Nancy Basket':(6.14,1.816),'Élan Béarnais':(6.09,1.75),'JDA Dijon Basket':(5.78,1.817),'BCM Gravelines-Dunkerque':(5.68,1.766),'Chorale Roanne Basket':(5.55,2.04),'Boulazac Basket Dordogne':(4.17,1.409),'Saint-Quentin Basket-Ball':(3.76,1.626)}
PAY={'U-JER':5,'B-AEK':5,'U-ARI':5.5,'U-PAO':3.6,'U-BAH':5,'B-GSM':4.5,'U-TTK':4,'B-UNI':5,'U-TNF':3.6,'B-UCAM':3.4,'B-AJB':3.2,'U-LJU':3.8,'U-BUD':3,'U-CLU':3,'U-VNC':3.4,'U-TRT':3.6,'U-MRO':3.5,'U-BCR':3,'U-NAP':2.6,'U-TRN':2.2,'B-ALBA':3.3,'U-ULM':2.5,'U-LLI':2,'B-TS':2.6,'U-BUR':2.4,'U-MAN':2.4,'U-BGS':2.4,'B-SBB':2.1,'B-SAB':2.6,'B-SPAR':1.6,'B-BAM':1.9,'B-BONN':1.7}
PAYD={'ACB':2.1,'LBA':1.7,'BSL':1.8,'BBL':1.4,'LNB':1.7,'ISR':1.1,'GBL':1.1,'ABA':1.0,'LKL':.8,'':.9}
# cost to the club of 1 EUR net. Anchors: Real Madrid 44.4 gross/23 net, Barcelona 36/18, Zalgiris 19.7/12, Bayern 18/9.5 (all BN). Rest are estimates.
TAX={'UAE':1.0,'TUR':1.28,'GRE':1.45,'ISR':1.5,'ESP':1.95,'ITA':1.62,'FRA':2.25,'GER':1.9,'LTU':1.64,'SRB':1.25,'MNE':1.18,'BIH':1.15,'SLO':1.6,'CRO':1.5,'ROU':1.3,'AUT':1.85,'SVK':1.45,'BUL':1.15,'POL':1.35,'CZE':1.35,'HUN':1.35,'BEL':1.9,'LAT':1.55,'GBR':1.8,'FIN':1.8,'POR':1.6,'AZE':1.18,'USA':1.0,'CAN':1.0,'MEX':1.0}
# personality: archetype, note.  Only published descriptions; everybody else stays 'neutral'
P='''mike james|strongwilled|BasketNews: a "difficult character" that has led to several suspensions and fines, and one of the best floor-raisers in Europe.
carsen edwards|strongwilled|Often described in interviews and podcasts as a difficult but not harmful character. Needs the ball and the green light.
elijah bryant|strongwilled|His club owner publicly criticised his attitude in 2026 (BasketNews).
vasilije micic|star|Reported public clash with coach Itoudis at Hapoel (BasketNews). Wants a leading role.
tyler dorsey|fiery|Served a one-month club suspension in autumn 2026 after criticising Olympiacos in public (BasketNews).
thomas walkup|leader|Defensive leader. Left Olympiacos for Dubai after a public contract dispute.
kendrick nunn|star|Star scorer. Suspended after a clash with Tyrique Jones in the 2025 Greek finals.
tyrique jones|fiery|Physical and emotional. Suspended after the 2025 Greek finals clash.
filip petrusev|star|Olympiacos coach Bartzokas publicly questioned his attitude (BasketNews).
dylan osetkowski|fiery|Was unexpectedly suspended by Partizan in 2025-26.
moses wright|fiery|Disciplined by Milan in 2026 after a pregame incident (BasketNews).
donatas motiejunas|leader|Praised for professionalism, leadership and mentoring young players.
tautvydas sabonis|pro|A key strength is his locker room presence (BasketNews).
bryant dunston|leader|Two-time champion. Toughness, leadership and a proven professional.
tj shorts|pro|Kept "a very professional attitude" even when his minutes were cut (BasketNews).
jonas valanciunas|leader|Teammates praise his personality, interior dominance and leadership.
dzanan musa|star|Took on a true leadership role, engaging with every teammate (BasketNews).
alpha diallo|fiery|Fiery, physical defender.
kostas papanikolaou|leader|Olympiacos captain, named as a mentor by teammates.
shaquielle mckissic|leader|Named as a great mentor by Olympiacos teammates.
sergio llull|leader|Real Madrid's captain and clutch symbol.
nicolo melli|glue|Coach Jasikevicius: contributes in countless ways beyond the stat sheet.
edgaras ulanovas|glue|Zalgiris veteran known for doing the dirty work.
arnas butkevicius|glue|Energy defender who accepts any role.
facundo campazzo|fiery|Relentless competitor who plays on emotion.
sasha vezenkov|pro|Quiet professional who leads by production.
nadir hifi|star|Confident scorer who has matured into a leader in Paris.
sylvain francisco|star|Explosive guard who grew into a leadership role at Zalgiris.
nick calathes|leader|Valued for immediate leadership and stability on the floor.
kostas sloukas|leader|Late-game leader with multiple titles.
alessandro pajola|glue|Brings defense, experience and leadership (BasketNews).
shane larkin|star|Franchise star and leader for years at Efes.
patty mills|leader|Champion known for culture and leadership.
juhann begarin|pro|Praised by BasketNews for showing great character.
khem birch|quiet|Quiet presence, nightmare matchup inside.
dario saric|pro|High basketball IQ and long experience.
walter tavares|quiet|Calm, steady presence.
edy tavares|quiet|Calm, steady presence.
tornike shengelia|leader|Vocal captain type.
nigel williams goss|leader|Steady floor leader.
marius grigonis|pro|Experienced shooter back in Kaunas.
georgios papagiannis|quiet|
jerian grant|glue|Does the defensive work next to stars.
cedi osman|pro|
victor wembanyama|pro|
nikola jokic|quiet|
luka doncic|star|
draymond green|fiery|Defensive brain, long history of technicals and suspensions.
dillon brooks|fiery|Physical defender with repeated suspensions.
lebron james|leader|'''
PERS={}
for l in P.split('\n'):
    a,b,c=l.split('|'); PERS[a]=(b,c)
# attribute anchors from how the players are known to play. Keys as in AK (build2.py)
A='''moses wright|spd 80,vrt 91,blk 84,int 76,str 74,iq 47,scr 62,mid 50,per 58
jonas valanciunas|spd 34,vrt 36,per 32,str 95,pst 90,fin 84,int 72,blk 55,scr 90,iq 80,drb 92,orb 90,mid 72
edy tavares|spd 36,vrt 50,per 38,int 92,blk 93,str 90,iq 82,scr 84,fin 84
walter tavares|spd 36,vrt 50,per 38,int 92,blk 93,str 90,iq 82,scr 84,fin 84
mathias lessort|spd 66,vrt 76,str 93,scr 88,fin 88,int 80,per 56,iq 68,ft 58
nikola milutinov|spd 48,vrt 54,scr 88,int 82,iq 82,orb 92,str 84,per 46
moustapha fall|spd 26,vrt 34,per 28,int 84,str 92,iq 80,scr 82,pas 66
donta hall|spd 72,vrt 88,fin 82,int 78,iq 62,mid 25,per 60
tyrique jones|spd 62,vrt 72,str 90,scr 84,fin 82,iq 62,per 54
sasha vezenkov|iq 93,thr 90,fin 86,spd 56,vrt 52,per 62,mid 84
kendrick nunn|iq 74,mid 90,spd 80,hnd 87
mike james|iq 78,hnd 92,mid 88,spd 74,per 58
carsen edwards|iq 61,thr 86,spd 82,vrt 78,pas 62,per 56,str 72,hnd 80
vasilije micic|iq 90,hnd 88,pas 90,spd 66
thomas walkup|iq 93,per 92,stl 84,pas 82,spd 72,thr 70
kostas sloukas|iq 95,pas 91,spd 46,per 40,ft 93
nick calathes|iq 92,pas 93,thr 48,ft 52,spd 50
facundo campazzo|iq 90,pas 92,stl 88,spd 78,per 80
sergio llull|iq 86,spd 54,per 46
nigel williams goss|iq 88,pas 84,spd 62
nicolo melli|iq 95,scr 86,per 72,int 74,spd 48
kostas papanikolaou|iq 90,per 78,spd 52
edgaras ulanovas|iq 86,per 74,spd 50
arnas butkevicius|iq 78,per 84,spd 70
marius grigonis|iq 82,thr 88,per 58
sylvain francisco|iq 74,spd 91,hnd 89,thr 82,per 66
azuolas tubelis|iq 76,spd 66,fin 86,pst 80,int 62,vrt 66
nadir hifi|iq 70,spd 86,thr 86,hnd 88,per 48
shane larkin|iq 86,spd 82,hnd 91,thr 87,per 60
bryant dunston|iq 88,int 82,spd 52,scr 82
alessandro pajola|iq 90,per 90,stl 86
nigel hayes davis|iq 90,thr 86,mid 84,per 76
evan fournier|iq 84,thr 86,mid 84,per 58
guerschon yabusele|iq 78,str 90,thr 80,vrt 72,spd 62
tornike shengelia|iq 86,pst 86,str 84
georgios papagiannis|spd 38,int 86,blk 88,iq 74,scr 80
isaac bonga|per 88,spd 78,iq 78
tj shorts|iq 86,spd 86,hnd 91,pas 90,per 50,thr 60
jerian grant|per 87,iq 82
alpha diallo|per 90,str 82,iq 76
victor wembanyama|int 99,blk 99,per 86,vrt 88,iq 90,spd 74,thr 80
nikola jokic|iq 99,pas 98,pst 98,spd 42,vrt 32,int 72,per 48
luka doncic|iq 97,pas 97,hnd 97,spd 60,per 56
shai gilgeous alexander|iq 95,mid 98,hnd 97,per 88
lebron james|iq 99,spd 80,str 95
draymond green|iq 97,per 88,int 90,thr 60
stephen curry|thr 99,iq 97,hnd 96,ft 98
rudy gobert|spd 52,per 62,int 96,blk 93,iq 80,mid 30
giannis antetokounmpo|spd 88,vrt 96,str 96,fin 99,int 92,iq 85
domantas sabonis|iq 92,pas 90,scr 94,spd 55,vrt 48,int 64,per 46
chris paul|iq 99,spd 55'''
ATT={}
for l in A.split('\n'):
    a,b=l.split('|'); ATT[a]={x.split()[0]:int(x.split()[1]) for x in b.split(',')}
# coaches: offence system, main coverage, tempo 0-100, demanding 1-20, development 1-20, discipline 1-20, rotation length, note
CO='''sarunas jasikevicius|motion|hedge|38|19|13|18|10|Extremely demanding. Defense first, every action rehearsed in detail.
saras jasikevicius|motion|hedge|38|19|13|18|10|Extremely demanding. Defense first, every action rehearsed in detail.
pedro martinez|rungun|press|90|18|16|14|11|Run and gun with a deep rotation, and very demanding about defensive effort.
zeljko obradovic|pnr|hedge|40|20|13|20|9|The most demanding coach in Europe. Pick-and-roll structure, discipline, defense.
georgios bartzokas|motion|switch|50|15|13|15|10|Read-and-react motion with constant off-ball movement, versatile switching defense.
ergin ataman|star|drop|62|11|8|9|9|Gives his stars freedom. Isolation and pick-and-roll for the best scorers.
pablo laso|rungun|drop|76|12|14|12|11|Fast break, early threes and freedom for talent.
sergio scariolo|pnr|matchup|50|15|11|15|10|Tactical chameleon: changes defenses within a game.
xavi pascual|stagger|drop|42|16|12|17|10|Scripted sets off screens and staggers, very precise execution.
ettore messina|pnr|drop|38|18|11|18|10|Strict half-court order on both ends.
dimitris itoudis|pnr|hedge|58|17|12|15|10|Spread pick-and-roll and vocal intensity.
ibon navarro|motion|switch|66|14|14|13|12|Deep rotation, sharing the ball, pressure on the ball.
andrea trinchieri|motion|hedge|56|18|14|17|10|Rich offensive playbook and constant demands.
luca banchi|motion|ice|46|14|13|14|11|Everybody touches the ball. Smart game plans.
oded kattash|drive|switch|66|11|13|10|10|Drive and kick with guards, plays off emotion.
dusan alimpijevic|pnr|hedge|56|16|13|14|10|Energy, aggressive coverages.
joan penarroya|rungun|drop|74|13|13|11|10|Quick threes and flow.
gordon herbert|pnr|drop|44|14|11|14|9|Simple hierarchy and toughness.
tuomas iisalo|pnr|press|88|17|15|15|10|Extreme pace, offensive rebounds, short shifts.
vassilis spanoulis|pnr|switch|50|14|13|14|9|Heavy pick-and-roll with a lead guard.
jaka lakovic|motion|switch|62|12|16|12|11|Modern motion, trusts young players.
frederic fauthoux|drive|switch|74|13|16|12|11|Drive and kick, ball pressure, young athletes.
sasa obradovic|pnr|hedge|48|18|10|17|9|Hard, physical and direct.
tomas masiulis|pnr|drop|45|14|14|15|10|Structured offense, defense and rebounding.
txus vidorreta|pnr|zone|38|14|8|15|10|Slow, smart and veteran friendly. Changes to zone.
erik spoelstra|motion|zone|44|16|18|17|9|Elite development and defensive variety.
steve kerr|motion|switch|68|11|14|11|11|Constant cutting and passing.
gregg popovich|motion|drop|50|18|17|18|10|Legendary standards.'''
COACH={}
for l in CO.split('\n'):
    x=l.split('|'); COACH[x[0]]=x[1:]
# individual development trainers known by name; other clubs use a member of their real assistant staff or a generic one
TRAINER={'E-ZAL':('Žygimantas Janavičius','guard')}
AFF={'OKL':'OKC','LIN':'BKN','AUS':'SA','MHU':'MEM','MCC':'DET','VAL':'PHX','RCR':'POR','WCB':'CHI','TEX':'DAL','CCG':'WSH','SCW':'GS','CLC':'CLE','SLC':'UTAH','GBO':'CHA','WES':'NY','SDC':'LAC','DEL':'PHI','CPS':'ATL','IWA':'MIN','STO':'SAC','RGV':'HOU','GRG':'DEN','OSC':'ORL','NOB':'IND','MNE':'BOS','CVL':'LAL','SXF':'MIA','RAP':'TOR','WIS':'MIL','LTN':'NO'}
DIV={'East':'ATL BOS BKN CHA CHI CLE DET IND MIA MIL NY ORL PHI TOR WSH'.split(),'West':'DAL DEN GS HOU LAC LAL MEM MIN NO OKC PHX POR SAC SA UTAH'.split()}
