"""Fill missing nationalities. Source: general knowledge and names, not a registry, so every value set here carries x.ne=1 (inferred).
Everyone not listed below is taken as a local of the club's own country."""
import json,sys
F='data.json';D=json.load(open(F));T={t['id']:t for t in D['teams']}
X={}
def a(ct,s):
    for n in s.split(','):X[n.strip()]=ct
a('USA',"Grant Sherfield,D'Mitrik Trice,Rj Gunn,Reggie Perry,Kahliel Spear,Anthony Leon Roy Jr,Jamiya Neal,Brandon Rush,Chavaughn Lewis,Tayler Persons,Joshua Ola-Joseph,Nathaniel Amir Pierre-Louis,Diante Baldwin,Galin Smith,Naje Smith,Jemel Rasheed Jones,Cameron Shelton,Hunter Justice Dean,Cole Hargrove,Antonio Jordano,Jyare Davis,Keith Andre Wesson Jr,Dontay Caruthers,Eral Penn,Tray Buchanan,Quincy Ford,Trevon Nykee Bluiett,Brady Skeens,Desure Buie,Clifford Matthew Coleman III,Mark Anthony Ogden Jr,Justin Jaworski,Mac McClung,Otis Antoine Livingston jr,Alonzo Verge,George Conditt IV,Paul Jorgensen,Brandon Childress,Alex Barcello,James Olusiji Akinjo,Cameron McGriff,Kyle Kuric,Wes Iwundu,Ronaldo Segu,Tevin Brown,Rasir Bolton,James Batemon,Mark Hughes,John Shurna,Landers Nolley II,DeAndre Pinckney,Jalen Lecque,Cleveland Melvin,Dontrez Styles,Hassan Diarra,Samari Curtis,Noah Horchler,DeVaughn Akoon-Purcell,Jacob Hutson,Chris Smith,Ja'Vier Francis,Justin Turner,Jordan McRae,Khalid Moore,Tyler Stevenson,Payton Willis,Ezra Manjon,Devonte Upson,Jordan Barnett,Ronald March,Jordan Walker,London Perrantes,Zeb Jackson,Lance Ware,Jarrod Uthoff,Jermaine Love,DJ Funderburk,Devin Cannady,Tyree Appleby,Elijah Childs,Hason Ward,Chris Coffey,Kendal Coleman,New Williams,Deondre Burns,Adonis Arms,Zac Cuthbertson,Jordan Floyd,Shannon Bogues,Adam Smith,Keshawn Justice,Tyrece Radford,Nic Pozoglou,Allerik Freeman,Ansley Almonor,David Green,Tevian Jones,Brandon Huntley-Hatfield,Nick Johnson,Eric Gaines,Damoni Harrison,Clevon Brown,Brandon Noel,Reggie Mesidor,JaQuan Carlos,Stanley Davis,Langston Wilson,Aaron Gray,Jacob Wiley,Dylan Andrews,Xander Rice,Flynn Boardman-Raffet,Javontae Hopkins,James Blackmon,Cam Hayes,Donovan Jackson,Daishon Smith,Ben Kovac")
a('SRB',"Aleksandar Langovic,Aleksa Novakovic,Nikola Jovanovic,Danko Brankovic,Mihajlo Andric,Aleksandar Aranitovic,Aleksa Ilic,Dragan Apic,Matija Lukic,Uros Sikanic,Stefan Todorovic,Djordje Bozic")
a('BIH',"Bogdan Zimonjic,Haris Bratanovic");a('CRO',"Kresimir Radovcic,Luka Kures,Jan Copot_,Mateo Dreznjak,Lovro Faganel_,Zvonimir Dujakovic,Dominik Mavra,Leon Radosevic,Nikola Maric,Josip Covic_")
a('MNE',"Vladimir Mihailovic,Dino Radoncic");a('SLO',"Matic Rebec,Gregor Glas,Aljaz Kunc");a('CAN',"Trae Bell-Haynes,Melvin Ejim,Caleb Agada,Aaron Best,Kassius Robertson,Ben Krikke,Grant Shephard")
a('ARG',"Nicolas Brussino,Maximo Fjellerup,Luka Bottiroli Roura");a('LAT',"Roberts Blumbergs");a('GBR',"Gabe Olaseni");a('POL',"Aleksander Balcerowski,Andrzej Pluta Jr.");a('DOM',"Jassel Perez,Joel Soriano,Angel Luis Delgado,Khory Rosembert Brunot,Anderson Garcia")
a('NED',"David N'Guessan");a('LTU',"Martinas Geben,Dominykas Stenionis,Lukas Uleckas,Tomas Dimša");a('BRA',"Caio Pacheco,Leonardo Meindl,Felipe dos Anjos,Rafael Luz");a('SWE',"Olle Lundqvist");a('CUB',"Yunio Barrueta");a('NGR',"Efemena Abogidi,John Ojiako,Francis Okoro");a('BLR',"Maksim Salash")
a('POR',"Diogo De Sousa Anjo Brito");a('CPV',"Owen Aquino Silva Brito");a('FIN',"Elias Valtonen");a('UKR',"Artem Pustovyi,Andrii Voinalovych");a('GEO',"Rati Andronikashvili");a('GHA',"Amida Brimah");a('COD',"Jordan Sakho,Johnathan Kasibabu");a('GAM',"Bakary Dibba");a('SSD',"Kur Kuath,Kuany Kuany");a('EST',"Kaspar Finn Martenson")
a('GUI',"AHMED Bamba");a('BUL',"Aleksandr Vezenkov,Radoslav Stanislav Raykov");a('SEN',"Fallou Ndiaye,Barra Njie");a('ANG',"Silvio de Sousa");a('FRA',"Kyllian Charles Michee,Jean-David Yombo Muila-Mwaka,Lian Boisa,Lucas Maniema");a('BEL',"Tim Lambrecht");a('CMR',"Daryl Doualla")
n=0;names=set()
for p in D['players']:
    t=T.get(p[8])
    if p[6] or not t:continue
    k=(p[1]+' '+p[2]).strip();names.add(k);ct=X.get(k) or {'UAE':'SRB'}.get(t['ctry'],t['ctry']);p[6]=ct;p[19]['ne']=1;n+=1
    if k=='Max Shulga':p[6]='UKR'
    # Nationality known, club trained in Spain or elsewhere: counts as homegrown there
print(n,'filled; unused:',[k for k in X if k not in names and not k.endswith('_')])
H={'Sedekerskis':'ESP'}
for p in D['players']:
    if p[2] in H:p[19]['hg']=H[p[2]];print('homegrown',p[1],p[2],p[6])
json.dump(D,open(F,'w'),ensure_ascii=False,separators=(',',':'))
