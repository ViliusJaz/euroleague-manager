"""Adds 29 more leagues to data.json.
usage: python3 add_world.py <folder with nw.json, wkr.json, wkc.json> <data.json in> <data.json out>
nw.json  = squads and statistics read from the leagues' own public pages (Genius Sports, PLK, KLS, ProA, FEB, LNP, MKOSZ, NKL, FPB, LNBP, P.League+), 29-30 Dec 2026
wkr.json = club rosters from Wikipedia for leagues without an open statistics page; wkc.json = club cities and arenas from Wikipedia
Budgets, payrolls and every overall are estimates. Players without published birth date, height or statistics get x.eb=1."""
import sys,json,re,math,os,unicodedata,collections
W,INP,OUT=sys.argv[1:4];HERE=os.path.dirname(os.path.abspath(__file__))
src=open(HERE+'/add_leagues.py',encoding='utf8').read();i=src.index('h=lambda s');j=src.index('# ---------- Australia');sys.argv=[sys.argv[0],W,INP,OUT]
import html,hashlib,glob;import numpy as np
d=json.load(open(INP,encoding='utf8'));exec(src[i:j])
NW=json.load(open(W+'/nw.json'));WK=json.load(open(W+'/wkr.json'));WC=json.load(open(W+'/wkc.json'))
norm=lambda s:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFKD',s.lower().replace('đ','d').replace('ł','l').replace('ø','o').replace('æ','ae')).encode('ascii','ignore').decode()).strip()
# code: name, home country, countries that count as local, level, average payroll, average budget, own coach nation, foreigners per squad (None = unknown), source
L={
'PLK':('POL','POL',-1.0,1500,3700,'nw'),'CRL':('CRO','CRO',-4.6,430,1200,'nw'),'KLS':('SRB','SRB',-5.4,260,750,'nw'),'HNB':('HUN','HUN',-3.6,1050,2700,'nw'),'SLB':('GBR','GBR',-5.0,520,2000,'nw'),'SBL':('SWE','SWE',-5.6,340,1050,'nw'),'GSL':('GEO','GEO',-6.6,320,800,'nw'),'LPB':('POR','POR',-4.6,480,1400,'nw'),'NKL':('LTU','LTU',-8,85,260,'nw'),'AD2':('ESP','ESP',-3.4,780,2100,'nw'),'IT2':('ITA','ITA',-3.6,900,2500,'nw'),'DE2':('GER','GER',-4.4,480,1700,'nw'),
'BNX':('BEL','BEL',-4.2,650,2100,'wk'),'LEB':('LAT','LAT',-5.4,330,950,'wk'),'FIN':('FIN','FIN',-4.8,380,1150,'wk'),'CZE':('CZE','CZE',-4,600,1700,'wk'),'VTB':('RUS','RUS',1.2,5200,10500,'wk'),
'CBA':('CHN','CHN',-1.8,3600,9500,'wk'),'PBA':('PHI','PHI',-4,1150,3400,'wk'),'TWN':('TPE','TPE',-3.8,1150,3600,'nw'),'IBL':('INA','INA',-6.2,330,1100,'nw'),'NZB':('NZL','NZL',-4.8,230,900,'nw'),
'BAL':('AFR','',-4.8,650,1800,'nw'),'CEB':('CAN','CAN',-3.4,330,1500,'nw'),'MEX':('MEX','MEX',-3.2,850,2400,'nw'),'BSN':('PUR','PUR',-2.6,900,2600,'wk'),'NBB':('BRA','BRA',-2.8,800,2400,'wk'),'LNA':('ARG','ARG',-3.8,480,1300,'wk'),'LUB':('URU','URU',-4.8,430,1200,'nw')}
KEY={'PLK':'POL','CRL':'CRO','KLS':'SRB','HNB':'HUN','SLB':'GBR','SBL':'SWE','GSL':'GEO','LPB':'POR','NKL':'LTU','AD2':'ESP','IT2':'ITA','DE2':'GER','BNX':'BNX','LEB':'LEB','FIN':'FIN','CZE':'CZE','VTB':'VTB','CBA':'CBA','PBA':'PBA','TWN':'TPE','IBL':'INA','NZB':'NZL','BAL':'AFR','CEB':'CAN','MEX':'MEX','BSN':'PUR','NBB':'NBB','LNA':'ARG','LUB':'URU'}
# pattern : id of a club that is already in the game, or '-' to leave it out
HAVE={'London Lions':'U-LLI','Zelli':'U-RIG','Zeļļi':'U-RIG','Śląsk':'U-WRO','Legia':'B-WARS','Vilpas':'B-VIL','Antwerp':'B-WGA','Falco-':'B-FAL','Pardubice':'B-PCE','Slavia':'B-SKS','FC Porto':'B-FCP','Cibona':'-','KK Zadar':'-','Sikh Warriors':'-','Bandits 2':'-'}
# club: short name|code|city|money factor
M={
'PLK':'Astoria=Astoria|AST|Bydgoszcz|.7;Anwil=Anwil|ANW|Wloclawek|1.5;Gliwice=Gliwice|GLI|Gliwice|.7;Trefl=Trefl Sopot|TRF|Sopot|1.4;Czarni=Czarni Slupsk|SLU|Slupsk|.9;Dąbrowa=Dabrowa|DAB|Dabrowa Gornicza|.8;Dziki=Dziki|DZI|Warsaw|1;Lublin=Start Lublin|LUB|Lublin|1.1;Górnik=Gornik|GOR|Walbrzych|.9;King=King Szczecin|SZC|Szczecin|1.3;Stal=Stal Ostrow|OST|Ostrow Wlkp.|1;Zastal=Zastal|ZGO|Zielona Gora|1;Pierniki=Torun|TOR|Torun|.9;Arka=Arka Gdynia|GDY|Gdynia|1.1',
'CRL':'Alkar=Alkar|ALK|Sinj|.7;Škrljevo=Skrljevo|SKR|Skrljevo|.8;Dinamo=Dinamo Zagreb|DIZ|Zagreb|1.3;Dubrava=Dubrava|DUB|Zagreb|.8;Dubrovnik=Dubrovnik|DBK|Dubrovnik|.9;Kvarner=Kvarner|KVA|Rijeka|.9;Samobor=Samobor|SAM|Samobor|.8;Split=Split|SPL|Split|2.2;Virtus=Virtus Zagreb|VZG|Zagreb|.6;Zabok=Zabok|ZAB|Zabok|.9',
'KLS':'Sloga=Sloga|SLG|Kraljevo|1;Metalac=Metalac|MTL|Valjevo|.9;Nis=Nis|NIS|Nis|1;Zlatibor=Zlatibor|ZLA|Cajetina|1.5;Kolubara=Kolubara|KOL|Lazarevac|.8;Tamis=Tamis|TAM|Pancevo|1;Cacak=Cacak 94|CAC|Cacak|.8;Hercegovac=Hercegovac|HER|Gajdobra|.8;Borac=Borac Zemun|BZE|Belgrade|.8;Bkk=BKK Radnicki|BKK|Belgrade|.9;Dynamic=Dynamic|DYN|Belgrade|1;Vojvodina=Vojvodina|VOJ|Novi Sad|1.2;Spd=SPD Radnicki|SPD|Kragujevac|1.1;Mladost=Mladost|MLA|Zemun|.9;Okk=OKK Beograd|OKK|Belgrade|1;Sloboda=Sloboda|SLO|Uzice|1.1',
'HNB':'Alba=Alba Fehervar|ALB|Szekesfehervar|1.1;Szolnok=Szolnok|SZO|Szolnok|1.3;Sopron=Sopron|SOP|Sopron|.8;Kecskem=Kecskemet|KEC|Kecskemet|1;Atomer=Paks|PAK|Paks|.9;Honv=Honved|HON|Budapest|.8;Kaposv=Kaposvar|KAP|Kaposvar|.8;DEAC=DEAC|DEB|Debrecen|1;Pécs=Pecs|PEC|Pecs|.8;Szede=Szeged|SZE|Szeged|1;Fóti=Foti Tigrisek|FOT|Fot|.8;OSE=OSE Lions|OSE|Oroszlany|1;Körmend=Kormend|KOR|Kormend|1',
'SLB':'Sheffield=Sheffield|SHE|Sheffield|1;Bristol=Bristol|BRF|Bristol|.9;Caledonia=Caledonia|CAL|East Kilbride|.9;Cheshire=Cheshire|CHP|Ellesmere Port|.9;Leicester=Leicester|LEI|Leicester|1.1;Liverpool=Liverpool|LIV|Liverpool|1;Manchester=Manchester|MAN|Manchester|1.2;Newcastle=Newcastle|NEW|Newcastle|1;Surrey=Surrey 89ers|SUR|Guildford|.8',
'SBL':'Luleå=Lulea|LUL|Lulea|1.2;Borås=Boras|BOR|Boras|1.1;Högsbo=Hogsbo|HOG|Gothenburg|.8;Jämtland=Jamtland|JAM|Ostersund|.9;Köping=Koping Stars|KOP|Koping|.9;Norrköping=Norrkoping|NOR|Norrkoping|1.5;Nässjö=Nassjo|NAS|Nassjo|.9;Sloga=Sloga Uppsala|SLU|Uppsala|.7;Södertälje=Sodertalje|SBK|Sodertalje|1.3;Umeå=Umea|UME|Umea|.8;Uppsala=Uppsala|UPP|Uppsala|1',
'GSL':'Akhal=Akhaltsikhe|AKH|Akhaltsikhe|.8;Batumi=Batumi|BAT|Batumi|1.2;Blek=Black Fortress|BLF|Tbilisi|1;Telavi=Telavi|TEL|Telavi|.8;Tsu=TSU|TSU|Tbilisi|1;Iverioni=Iverioni|IVE|Tbilisi|.9;Ksu=KSU Kavkasia|KSU|Tbilisi|1.2;Margveti=Margveti|MAR|Zestafoni|.8;Orbi=Orbi|ORB|Tbilisi|1;Rustavi=Rustavi|RUS|Rustavi|1.3;Kutaisi=Kutaisi|KUT|Kutaisi|1.2',
'LPB':'Ovarense=Ovarense|OVA|Ovar|.9;Portimonense=Portimonense|PTM|Portimao|.7;Oliveirense=Oliveirense|OLI|Oliveira de Azemeis|1.1;Vitória=Vitoria SC|VIT|Guimaraes|.8;Madeira=CAB Madeira|CAB|Funchal|.7;Esgueira=Esgueira|ESG|Aveiro|.7;Benfica=Benfica|BEN|Lisbon|2.6;Póvoa=Povoa|POV|Povoa de Varzim|.7;Sporting=Sporting CP|SCP|Lisbon|2;Queluz=Queluz|QUE|Queluz|.6;Braga=SC Braga|BRG|Braga|.8',
'NKL':'Telšių=Telsiai|TLS|Telsiai|1.1;Jurbark=Jurbarkas-Karys|JUR|Jurbarkas|1.2;Žalgiris=Zalgiris-2|ZA2|Kaunas|1.2;Kėdain=Kedainiai|KED|Kedainiai|.9;Alytaus=Alytus|ALY|Alytus|1.1;Nept=Neptunas-2|NE2|Klaipeda|.7;Marijamp=Suduva|SUD|Marijampole|1.1;Plung=Olimpas|PLU|Plunge|1.1;Kreting=Kretinga|KRE|Kretinga|.9;Vytis=Vytis-VDU|VYT|Sakiai|.9;Omega=Omega-Tauras|OME|Kaunas dist.|1.1;Rytas=Rytas-2|RY2|Vilnius|1.1;Perlas=Perlas Go|PER|Vilkaviskis|1.2;Mažeik=Mazeikiai|MAZ|Mazeikiai|1.1;Šilut=Silute|SIL|Silute|1;Atletas=Atletas|ATL|Kaunas dist.|.7;Stekas=Stekas|STK|Ukmerge|.9;Palang=Palanga|PAL|Palanga|1',
'AD2':'Gran Canaria=Gran Canaria|GCA|Las Palmas|5;Estudiantes=Estudiantes|EST|Madrid|1.9;Granada=Granada|GRN|Granada|2.6;Ourense=Ourense|OUR|Ourense|1;Caja 87=Betis (Caja 87)|C87|Seville|1.2;Palencia=Palencia|PLC|Palencia|1;Oviedo=Oviedo|OVI|Oviedo|1;Menorca=Menorca|MEN|Mahon|1.1;Tizona=Tizona|TIZ|Burgos|1;Gipuzkoa=Gipuzkoa|GIP|San Sebastian|1;Palmer=Palmer Palma|PMA|Palma|.8;Fuenlabrada=Fuenlabrada|FUE|Fuenlabrada|1.1;Cantabria=Cantabria|CTB|Torrelavega|.8;Fibwi=Fibwi Palma|FIB|Palma|.9;Alicante=Alicante|ALI|Alicante|1;Zamora=Zamora|ZAM|Zamora|.7;Albacete=Albacete|ABC|Albacete|.7;Córdoba=Coto Cordoba|COR|Cordoba|.6',
'IT2':'Sassari=Sassari|SAS|Sassari|3.2;Vigevano=Vigevano|VIG|Vigevano|.6;Montecatini=Montecatini|MTC|Montecatini|.7;Pistoia=Pistoia|PIS|Pistoia|1.1;Cento=Cento|CEN|Cento|.7;Rimini=Rimini|RIM|Rimini|1.2;Torino=Torino|TOR|Turin|1.4;Juvecaserta=Juvecaserta|JCE|Caserta|.9;Pesaro=Pesaro|PES|Pesaro|1.4;Rieti=Rieti|RIE|Rieti|1;Brindisi=Brindisi|BRI|Brindisi|1.4;Urania=Urania Milano|URM|Milan|.8;Livorno=Livorno|LIV|Livorno|.9;Mestre=Mestre|MES|Mestre|.7;Ruvo=Ruvo|RUV|Ruvo di Puglia|.7;Forlì=Forli|FOR|Forli|1.1;Avellino=Avellino|AVE|Avellino|.9;Fortitudo=Fortitudo Bologna|FBO|Bologna|1.6;Cremona=Juvi Cremona|JCR|Cremona|.7;Cividale=Cividale|CIV|Cividale|.9',
'DE2':'Artland=Artland|ART|Quakenbruck|.8;Börde=Borde Baskets|SBB|Magdeburg|.8;Kirchheim=Kirchheim|KIR|Kirchheim|.8;Bremerhaven=Bremerhaven|BHV|Bremerhaven|.9;Paderborn=Paderborn|PAD|Paderborn|.8;Köln=RheinStars|KOE|Cologne|1;ETB=ETB Miners|ETB|Essen|.7;OrangeAcademy=OrangeAcademy|OAC|Ulm|.7;Bayreuth=Bayreuth|BAY|Bayreuth|1.1;Tübingen=Tubingen|TUB|Tubingen|1;Karlsruhe=Karlsruhe|KAR|Karlsruhe|1;Crailsheim=Crailsheim|CRA|Crailsheim|1.5;Heidelberg=Heidelberg|HDB|Heidelberg|1.8;Nürnberg=Nuremberg|NUR|Nuremberg|1;GIESSEN=Giessen 46ers|GIE|Giessen|1.2;Koblenz=Koblenz|KOB|Koblenz|.8;Bochum=Bochum|BOC|Bochum|.8;Göttingen=Gottingen|GOT|Gottingen|1.4',
'BNX':'Donar=Donar|DON|Groningen|1.1;Heroes=Den Bosch|DBO|Den Bosch|1.1;Landstede=Landstede|LAN|Zwolle|.8;Rotterdam=Rotterdam|ROT|Rotterdam|.7;Leiden=Leiden|LEI|Leiden|1.1;Brussels=Brussels|BRU|Brussels|.9;Liège=Liege|LIE|Liege|.7;Mechelen=Mechelen|MEC|Mechelen|1.1;Kortrijk=Kortrijk|KOR|Kortrijk|.7;Leuven=Leuven|LEU|Leuven|.8;Limburg=Limburg|LIM|Hasselt|1.1;Mons=Mons|MON|Mons|1;Aalst=Okapi Aalst|AAL|Aalst|.8;Oostende=Oostende|OOS|Ostend|2;Spirou=Spirou|SPI|Charleroi|1.2',
'LEB':'Pärnu=Parnu|PAR|Parnu|1;Kalev=Kalev|KAL|Tallinn|2.4;Liepāja=Liepaja|LIE|Liepaja|.9;Ogre=Ogre|OGR|Ogre|.9;Ventspils=Ventspils|VEN|Ventspils|1.2;Keila Basket=Keila Basket|KEB|Keila|.7;Keila KK=Keila KK|KKK|Keila|.5;Latvijas=Latvijas Univ.|LUN|Riga|.7;Ekselences=Riga Juniors|RIJ|Riga|.4;TalTech=TalTech|TAL|Tallinn|.8;Tartu=Tartu|TAR|Tartu|1.1;Valmiera=Valmiera|VAL|Valmiera|.8;VEF=VEF Riga|VEF|Riga|3;Viimsi=Viimsi|VII|Viimsi|.7',
'FIN':'Seagulls=Seagulls|HSG|Helsinki|1.3;Kataja=Kataja|KAT|Joensuu|1.1;Kauhajo=Karhu|KAU|Kauhajoki|1.1;Korihait=Korihait|KHA|Uusikaupunki|.7;Kouvot=Kouvot|KOU|Kouvola|.9;KTP=KTP|KTP|Kotka|1.1;Nokia=BC Nokia|NOK|Nokia|1;Pyrintö=Pyrinto|PYR|Tampere|.9;Loimaa=Bisons Loimaa|LOI|Loimaa|.8',
'CZE':'Nymburk=Nymburk|NYM|Nymburk|2.2;Brno=Brno|BRN|Brno|1;Děčín=Decin|DEC|Decin|.8;Ostrava=Ostrava|OSV|Ostrava|.8;Opava=Opava|OPA|Opava|1;USK=USK Praha|USK|Prague|.9;Prostějov=Prostejov|PRO|Prostejov|.6',
'VTB':'CSKA=CSKA Moscow|CSK|Moscow|2.4;Zenit=Zenit|ZEN|St Petersburg|2;UNICS=UNICS|UNX|Kazan|1.7;Lokomotiv=Lokomotiv Kuban|LOK|Krasnodar|1.5;Avtodor=Avtodor|AVT|Saratov|.45;Enisey=Enisey|ENI|Krasnoyarsk|.5;Nizhny=Nizhny Novgorod|NNO|Nizhny Novgorod|.5;Parma=Parma|PRM|Perm|.75;Samara=Samara|SMR|Samara|.45;Uralmash=Uralmash|URA|Yekaterinburg|.9',
'CBA':'Shanghai=Shanghai|SHA|Shanghai|1.5;Liaoning=Liaoning|LNG|Shenyang|1.4;Beijing Ducks=Beijing Ducks|BJD|Beijing|1.4;Xinjiang=Xinjiang|XIN|Urumqi|1.2;Jilin=Jilin|JIL|Changchun|.7;Guangzhou=Guangzhou|GZL|Guangzhou|.9;Shandong=Shandong|SHD|Jinan|1.1;Shanxi=Shanxi|SHX|Taiyuan|1;Jiangsu=Jiangsu|JIA|Suzhou|.6;Guangdong=Guangdong|GDT|Dongguan|1.5;Golden Bulls=Zhejiang GB|ZGB|Hangzhou|1.2;Fujian=Fujian|FUJ|Jinjiang|.6;Shenzhen=Shenzhen|SZN|Shenzhen|1.1;Qingdao=Qingdao|QIN|Qingdao|.8;Tianjin=Tianjin|TIA|Tianjin|.6;Zhejiang Lions=Guangsha|ZGS|Hangzhou|1.4;Sichuan=Sichuan|SIC|Chengdu|.6;Royal=Beijing Royal|BJR|Beijing|.9;Nanjing=Nanjing|NAN|Nanjing|.6;Ningbo=Ningbo|NIN|Ningbo|.6',
'PBA':'Ginebra=Ginebra|GIN|Manila|1.4;San Miguel Beer=San Miguel|SMB|Manila|1.4;TNT=TNT|TNT|Manila|1.3;Meralco=Meralco|MER|Manila|1.1;Magnolia=Magnolia|MAG|Manila|1.1;Rain=Rain or Shine|ROS|Manila|.9;NLEX=NLEX|NLX|Manila|1;Phoenix=Phoenix|PHX|Manila|.8;Converge=Converge|CON|Manila|.9;Blackwater=Blackwater|BLW|Manila|.7;Terrafirma=Terrafirma|TER|Manila|.6;Titan=Titan Ultra|TIT|Manila|.8',
'TWN':'Fubon=Fubon Braves|FUB|Taipei|1.1;Yankey=Yankey Ark|YAN|Taichung|.9;Pauian=Pauian Pilots|PIL|Taoyuan|1;Ghost=GhostHawks|TSG|Tainan|.9;Formosa=Dreamers|DRE|Taichung|1;Hsinchu=Lioneers|HSI|Hsinchu|.9;Kaohsiung=Aquas|KAO|Kaohsiung|1;DEA=CTBC DEA|DEA|New Taipei|1.1;Kings=New Taipei Kings|NTK|New Taipei|1.1;Mars=Taishin Mars|MRS|Taipei|1;Leopards=Leopards|LPD|Taoyuan|1',
'IBL':'Hornbills=Hornbills|HBL|Bogor|1;Dewa=Dewa United|DEW|Tangerang|1.3;Hangtuah=Hangtuah|HAN|Bandung|.9;Kesatria=Kesatria|KES|Solo|.9;Pacific=Pacific Caesar|PCF|Surabaya|.7;Pelita=Pelita Jaya|PJY|Jakarta|1.5;Rajawali=Rajawali Medan|RAJ|Medan|.8;RANS=RANS Simba|RAN|Bogor|1.1;Satria=Satria Muda|SMU|Bandung|1.4;Satya=Satya Wacana|SWS|Salatiga|.6;Tangerang=Tangerang Hawks|TGH|Tangerang|.8',
'NZB':'Auckland=Tuatara|TUA|Auckland|1.2;Canterbury=Rams|RAM|Christchurch|1.1;Franklin=Franklin Bulls|FRB|Pukekohe|.9;Hawkes=Hawke\'s Bay|HBH|Napier|1;Manawatu=Manawatu Jets|MNJ|Palmerston North|.8;Nelson=Nelson Giants|NEL|Nelson|1;Otago=Otago Nuggets|OTA|Dunedin|1;Southland=Southland|SOU|Invercargill|.9;Taranaki=Taranaki Airs|TNK|New Plymouth|.9;Tauranga=Tauranga Whai|WHA|Tauranga|.9;Wellington=Wellington Saints|WEL|Wellington|1.2',
'BAL':'Egypt=Al Ahly Cairo|AHL|Cairo|1.6;Libya=Al Ahly Ly|ALY|Benghazi|1.5;Dakar=Ville de Dakar|DAK|Dakar|.7;Africain=Club Africain|CAF|Tunis|1.1;Dar City=Dar City|DAR|Dar es Salaam|.8;Rabat=FUS Rabat|FUS|Rabat|1;JCA=JCA Kings|JCA|Abidjan|.6;Joburg=Joburg Giants|JOB|Johannesburg|.7;Maktown=Maktown Flyers|MAK|Makurdi|.8;Nairobi=City Thunder|NAI|Nairobi|.6;Petro=Petro de Luanda|PET|Luanda|1.7;RSSB=RSSB Tigers|RSS|Kigali|.9',
'CEB':'Brampton=Honey Badgers|BRA|Brampton|1;Calgary=Surge|CGY|Calgary|1.1;Edmonton=Stingers|EDM|Edmonton|1;Montr=Alliance|MTL|Montreal|1.1;Niagara=River Lions|NIA|St. Catharines|1;Ottawa=BlackJacks|OTT|Ottawa|1;Saskatoon=Mamba|SAS|Saskatoon|.8;Scarborough=Shooting Stars|SCA|Toronto|1.1;Vancouver Bandits=Bandits|VAN|Langley|1;Winnipeg=Sea Bears|WPG|Winnipeg|1.1',
'MEX':'Fuerza=Fuerza Regia|MTY|Monterrey|1.4;Freseros=Freseros|IRA|Irapuato|.8;Santos=Santos Potosi|SLP|San Luis Potosi|.8;Diablos=Diablos Rojos|DIA|Mexico City|1.6;Correcaminos=Correcaminos|UAT|Ciudad Victoria|.6;Dorados=Dorados|CHI|Chihuahua|.9;Calor=Calor Cancun|CAN|Cancun|1;Lobos=Lobos Plateados|PUE|Puebla|.9;Astros=Astros|JAL|Guadalajara|1.2;Mineros=Mineros|ZAC|Zacatecas|1;Gambusinos=Gambusinos|FRE|Fresnillo|.8;Abejas=Abejas Leon|LEO|Leon|1;Panteras=Panteras|AGS|Aguascalientes|.9;Soles=Soles Mexicali|MXL|Mexicali|1.1',
'BSN':'Germ=San German|SGE|San German|1;Santurce=Santurce|SAN|San Juan|1.4;Fajardo=Fajardo|FAJ|Fajardo|.8;Arecibo=Arecibo|ARE|Arecibo|1.1;Caguas=Caguas|CAG|Caguas|1.1;Carolina=Carolina|CRL|Canovanas|1;Mayag=Mayaguez|MAY|Mayaguez|.9;Ponce=Ponce|PON|Ponce|1.2;Quebradillas=Quebradillas|QUE|Quebradillas|1.1;Aguada=Aguada|AGU|Aguada|.8;Bayam=Bayamon|BAY|Bayamon|1.5;Guaynabo=Mets Guaynabo|GUA|Guaynabo|1',
'NBB':'Bauru=Bauru|BAU|Bauru|1.1;Botafogo=Botafogo|BOT|Rio de Janeiro|.6;Corinthians=Corinthians|CTH|Sao Paulo|.8;Flamengo=Flamengo|FLA|Rio de Janeiro|2;Fortaleza=Cearense|CEA|Fortaleza|.8;Franca=Franca|FRC|Franca|2;Minas=Minas|MIN|Belo Horizonte|1.6;Mogi=Mogi|MOG|Mogi das Cruzes|.7;Paulistano=Paulistano|PLT|Sao Paulo|.9;Pinheiros=Pinheiros|PIN|Sao Paulo|1;São José=Sao Jose|SJO|Sao Jose dos Campos|.8',
'LNA':'Argentino=Argentino Junin|ARJ|Junin|.8;Atenas=Atenas|ATE|Cordoba|.9;Boca=Boca Juniors|BOC|Buenos Aires|1.7;Olímpico=Olimpico|OLI|La Banda|.9;Ferro=Ferro|FER|Buenos Aires|.9;Gimnasia=Gimnasia CR|GCR|Comodoro Rivadavia|1.1;Lanús=Lanus|LAS|Lanus|.7;Peñarol=Penarol MdP|PEM|Mar del Plata|1;Quimsa=Quimsa|QUI|Santiago del Estero|1.6;Regatas=Regatas|REG|Corrientes|1.2;Lorenzo=San Lorenzo|SLA|Buenos Aires|.9;Martín=San Martin|SMC|Corrientes|.8;La Uni=La Union|LUF|Formosa|.9',
'LUB':'AGUADA=Aguada|AGD|Montevideo|1.3;ATENAS=Atenas (URU)|ATM|Montevideo|.7;BIGUA=Bigua|BIG|Montevideo|1;SPORTING=Defensor Sp.|DEF|Montevideo|1.1;GOES=Goes|GOE|Montevideo|.8;HEBRAICA=Hebraica Macabi|HMA|Montevideo|1;LARR=Larranaga|LAR|Montevideo|.6;MALVIN=Malvin|MAL|Montevideo|1;NACIONAL=Nacional|NAC|Montevideo|1.4;PEÑAROL=Penarol|PNR|Montevideo|1.4;UNION=Union Atletica|UAT|Montevideo|.7;URUNDAY=Urunday|URU|Montevideo|.7'}
MM={}
for k,v in M.items():
    MM[k]=[(p.split('=')[0],p.split('=',1)[1].split('|')) for p in v.split(';') if '=' in p]
FULL={'LUB':{'BIGUA':'Club Biguá','SPORTING':'Defensor Sporting','GOES':'Club Atlético Goes','HEBRAICA':'Hebraica Macabi','AGUADA':'Club Atlético Aguada','ATENAS':'Club Atlético Atenas','LARR':'Larrañaga','MALVIN':'Club Malvín','NACIONAL':'Club Nacional','PEÑAROL':'Club Atlético Peñarol','UNION':'Unión Atlética','URUNDAY':'Urunday Universitario'},
'GSL':{'Tsu':'TSU Tbilisi','Blek':'Black Fortress','Ksu':'KSU Kavkasia'},
'KLS':{'Bkk':'BKK Radnicki','Spd':'SPD Radnicki','Okk':'OKK Beograd','Nis':'KK Nis','Sloga':'KK Sloga Kraljevo','Metalac':'KK Metalac Valjevo','Sloboda':'KK Sloboda Uzice','Tamis':'KK Tamis Pancevo','Kolubara':'KK Kolubara','Zlatibor':'KK Zlatibor','Mladost':'KK Mladost Zemun','Vojvodina':'KK Vojvodina','Dynamic':'KK Dynamic Belgrade','Hercegovac':'KK Hercegovac'},
'BAL':{'Egypt':'Al Ahly Cairo','Libya':'Al Ahly Ly Benghazi','Dakar':'ASC Ville de Dakar','Africain':'Club Africain','Rabat':'FUS Rabat','JCA':'JCA Kings Abidjan','Joburg':'Joburg Giants','Maktown':'Maktown Flyers','Nairobi':'Nairobi City Thunder','Petro':'Petro de Luanda','RSSB':'RSSB Tigers','Dar City':'Dar City'},
'VTB':{'CSKA':'CSKA Moscow','Zenit':'Zenit Saint Petersburg','UNICS':'UNICS Kazan','Lokomotiv':'Lokomotiv Kuban','Avtodor':'Avtodor Saratov','Enisey':'Enisey Krasnoyarsk','Nizhny':'BC Nizhny Novgorod','Parma':'Parma Perm','Samara':'BC Samara','Uralmash':'Uralmash Yekaterinburg'},
'PBA':{'Magnolia':'Magnolia Hotshots'},'LEB':{'Kalev':'BC Kalev','TalTech':'TalTech Basketball','Tartu':'Tartu Ülikool','Latvijas':'Latvijas Universitāte'},'BNX':{'CityX':'Mons','Spirou':'Spirou Charleroi','Oostende':'BC Oostende'}}
BALC={'AHL':'EGY','ALY':'LBA','DAK':'SEN','CAF':'TUN','DAR':'TAN','FUS':'MAR','JCA':'CIV','JOB':'RSA','MAK':'NGR','NAI':'KEN','PET':'ANG','RSS':'RWA'};CTB={'BNX':{'DON':'NED','DBO':'NED','LAN':'NED','ROT':'NED','LEI':'NED'},'LEB':{'PAR':'EST','KAL':'EST','KEB':'EST','KKK':'EST','TAL':'EST','TAR':'EST','VII':'EST'},'BAL':BALC}
CMAP={'NGA':'NGR','NIG':'NGR','NIG/USA':'NGR','PRI':'PUR','SRV':'SRB','GRN':'GRN','ITALIA':'ITA','IND':'INA','LVA':'LAT','LVI':'LAT','DEU':'GER','HRV':'CRO','SVN':'SLO','PRT':'POR','GRC':'GRE','DNK':'DEN','NLD':'NED','CHE':'SUI','BGR':'BUL','ZAF':'RSA','URY':'URU','PHL':'PHI','TWN':'TPE','CHL':'CHI','PRY':'PAR','DZA':'ALG','AGO':'ANG','GIN':'GUI','COG':'CGO','IRN':'IRI','IDN':'INA','ENG':'GBR','SCO':'GBR','WAL':'GBR','ROM':'ROU','MKD':'MKD','LIB':'LBN','ANG':'ANG','SWE':'SWE','LTH':'LTU','Polska':'POL','Stany Zjednoczone':'USA','Estonia':'EST','Łotwa':'LAT','Szwecja':'SWE','Serbia':'SRB','Czechy':'CZE','Francja':'FRA','Chorwacja':'CRO','Nigeria':'NGR','Belgia':'BEL','Czarnogóra':'MNE','Angola':'ANG','Bośnia i Hercegowina':'BIH','Norwegia':'NOR','Kanada':'CAN','Węgry':'HUN','Ukraina':'UKR'}
def ctn(c):
    c=(c or '').strip();c=CMAP.get(c,c)
    if '/' in c or '-' in c:c=re.split('[/-]',c)[0]
    return CMAP.get(c.upper(),c.upper()) if len(c)<=3 else c.upper()[:3]
# first and last names seen with a known nationality decide for players without one
FN=collections.defaultdict(collections.Counter);LN=collections.defaultdict(collections.Counter)
def learn(f,l,ct):
    if not ct:return
    for w in norm(f).split()[:1]:FN[w]['USA' if ct in('USA','CAN') else ct]+=1
    for w in norm(l).split()[:1]:LN[w]['USA' if ct in('USA','CAN') else ct]+=1
for p in d['players']:learn(p[1],p[2],p[6])
for v in NW.values():
    for t in v:
        for p in t['pl']:p['ct']=ctn(p['ct']);learn(p['f'],p['l'],p['ct'])
def guess(f,l,home):
    a=FN.get((norm(f).split() or [''])[0],{});b=LN.get((norm(l).split() or [''])[0],{});u=a.get('USA',0)*1.2+b.get('USA',0);n=sum(a.values())+sum(b.values())-a.get('USA',0)-b.get('USA',0)
    if home=='SRB':return 'SRB' if re.search(r'(ic|ov|ev|ski)$',norm(l)) or u<2 else 'USA'
    if home=='SWE':return 'SWE' if re.search(r'(son|berg|strom|gren|qvist|kvist|lund|dahl|stedt|borg|sjo|holm)$',norm(l)) and norm(f) not in('jordan','jalen','tyler') or u<n+1.5 else 'USA'
    return 'USA' if u>n+1.2 else home
# known names whose level the public has a view on (estimate, 26-27)
STAR={'VTB':dict([('Melo Trimble',75),('Antonius Cleveland',74),('Casper Ware',70),('Livio Jean-Charles',72),('Nikita Kurbanov',68),('Semyon Antonov',66),('Ivan Ukhov',68),('Samson Ruzhentsev',69),('Alexey Shved',71),('Vince Hunter',72),('Luka Mitrovic',72),('Luka Mitrović',72),('Xavier Rathan-Mayes',73),('Dmitry Kulagin',69),('Mikhail Kulagin',68),('Patrick Miller',72),('Jalen Reynolds',74),('Trent Frazier',75),('Nenad Dimitrijevic',76),('Nenad Dimitrijević',76),('Tonye Jekiri',72),('Daryl Macon',72),('Marcus Bingham Jr.',73),('Marcus Bingham',73),('Andrey Vorontsevich',65),('Andrey Lopatin',68),('Vsevolod Ishchenko',68),('Kirill Elatontsev',67)]),
'CBA':dict([('Hu Jinqiu',69),('Zhao Rui',67),('Zhang Zhenlin',67),('Hu Mingxuan',67),('Xu Jie',66),('Zhou Qi',70),('Zhao Jiwei',68),('Guo Ailun',66),('Cheng Shuaipeng',65),('Sun Minghui',67),('Wu Qian',64),('Liao Sanning',65),('Cui Yongxi',66),('Zhu Junlong',65),('Shen Zijie',67),('He Xining',66),('Wang Zhelin',66),('Fu Hao',63),('Han Dejun',62),('Wang Junjie',66),('Edmond Sumner',74),('Kyle Fogg',72)]),
'PBA':dict([('June Mar Fajardo',67),('Scottie Thompson',64),('Justin Brownlee',68),('CJ Perez',64),('Calvin Oftana',64),('Robert Bolick',64),('Arvin Tolentino',64),('Chris Newsome',62),('Japeth Aguilar',62),('RJ Abarrientos',63),('Kai Sotto',66)])}
ST_=collections.Counter();MADE=[];used=set(t['id'] for t in d['teams']);PAL=['#0b3f8f #ffffff','#c8102e #ffffff','#00693e #ffffff','#111111 #f2a900','#5b2a86 #ffffff','#e8590c #111111','#0a7e8c #ffffff','#7a1f2b #f0c27b','#1d3557 #e63946','#f2b705 #1b1b1b','#2b6cb0 #f6e05e','#264d3b #e9c46a']
NAMES=collections.defaultdict(lambda:([],[]))
for lg,(kk,*_) in L.items():
    for t in NW.get(KEY[lg],[])+([] if lg not in WK and KEY[lg] not in WK else WK.get(KEY[lg],[])):
        for p in t['pl']:
            if p['ct'] and ctn(p['ct'])!='USA' and p['l']:NAMES[ctn(p['ct'])][0].append((p['f'].split() or [''])[0]);NAMES[ctn(p['ct'])][1].append(p['l'].split()[0])
def arena(lg,full,sh,city):
    best=None
    for r in WC.get(KEY[lg],[])+[[t['n'],*t['cl'],t['arena'],t['cap']] for t in WK.get(KEY[lg],[])]:
        s=' '.join(map(str,r[:3]));GW={'basket','basketball','club','arena','united','city','sports','sport','baskets','boca'};w=[x for x in norm(sh).split() if len(x)>3 and x not in GW] or norm(sh).split()
        if any(x in norm(s) for x in w) or (norm(full).split() and any(len(x)>4 and x not in GW and x in norm(s) for x in norm(full).split())):
            a=[c for c in r[1:] if re.search(r'(?i)arena|hall|gym|cent(re|er)|coliseum|coliseo|estadio|stadium|pavil|gin[aá]sio|aren|hala|halle|salle|forum|dome|sporthal|park|auditorium|auditorio|domo|fyrishov|gor |kisahalli|palac',str(c)) and len(str(c))<60];c=[int(re.sub(r'\D','',str(x))) for x in r[1:] if re.fullmatch(r'\d{1,2}[,. ]\d{3}|\d{3,5}',str(x).strip()) and not 1880<int(re.sub(r'\D','',str(x)))<2028]
            if a:return re.sub(r'<.*|\[\[|\]\]|\(cap.*','',a[0]).strip(),(c[0] if c else 0)
            best=best or ('',c[0] if c else 0)
    return best or ('',0)
CO={'PLK':0}
def coachname(lg,t,home):
    c=re.sub(r'\*|\{\{.*?\||\(.*?\)|\||\}|flagicon','',(t.get('coach','').split('|')+[''])[1 if lg=='IT2' else 0]).strip() if lg not in('PBA','BNX','CBA') else (re.findall(r'(?:\*|\|)\s*(?:\{\{[^|]*\|\|)?(?:[A-Z]{3}\|)?([A-Z][^|*{}]+)$',t.get('coach','')) or [''])[0].strip()
    m=re.search(r'\d{4}',t.get('coach',''));c=re.sub(r'^[A-Z]{3}\b ?','',c) if re.match(r'^[A-Z]{3}[A-Z][a-z]',c) else c
    if len(c)>4 and ' ' in c and len(c)<34 and not re.search(r'[\d=<>\[\]:]',c):return c,int(m[0]) if m and 1935<int(m[0])<2005 else 0,1
    return '',0,0
CC=re.sub
def coachtab(lg,full,sh):
    for r in WC.get(KEY[lg],[]):
        if any(len(x)>3 and x in norm(' '.join(map(str,r[:2]))) for x in norm(full+' '+sh).split()):
            x=re.sub(r'\(.*?\)|\{.*','',str(r[-1])).strip()
            if re.fullmatch(r"[A-ZÁÉÍÓÚŠŽČ][^\d,]+ [A-ZÁÉÍÓÚŠŽČ][^\d,]+",x) and lg in('CEB','NZB','IBL','MEX'):return x
    return ''
def dobest(k,r):
    a=26.2+(h(k+'a')-.5)*9+(1.5 if r and r[1]>22 else -1.8 if not r or r[1]<9 else 0);return '%d-%02d-15'%(int(2026.9-a),1+int(h(k+'m')*12)%12 or 1)
GEN=[];EST_=set();nP=0;OLD={t['id']:t for t in d['teams']};kn=0;merged=0;allnames={(norm(p[1])+' '+norm(p[2])):p for p in d['players']}
def rating_wk(lg,p,lvl,k,mny,ct,home):
    if (p['n'] if 'n' in p else '') and p['n'] in STAR.get(lg,{}):return STAR[lg][p['n']]
    n=(p['f']+' '+p['l']).strip()
    if n in STAR.get(lg,{}):return STAR[lg][n]
    y=int(p['born'][:4]) if p['born'] else 0;age=2026.8-y if y else 26.5;loc=(ct==home)
    o=59.2+lvl*.95+(0 if loc else 5.2)+math.log(max(.3,mny))*2.6+(h(k+'o')+h(k+'q')-1)*6.2
    if age<19:o-=7
    elif age<21:o-=4
    elif age<23:o-=1.6
    elif age>36:o-=2.5
    elif age>33:o-=.6
    return o
for lg,(ct0,home,lvl,pay0,bud0,srcs) in L.items():
    k0=KEY[lg];TT=[dict(t,src='nw') for t in NW.get(k0,[])]
    if srcs=='wk' or lg=='TWN':
        for t in WK['TWN' if lg=='TWN' else k0]:
            if len(t['pl'])>=(7 if lg in('BSN','LNA','NBB') else 8):TT.append(dict(id=t['a'],name=t['n'],coach=t['coach'],pl=t['pl'],src='wk'))
    out=[]
    for t in TT:
        hv=next((v for k,v in HAVE.items() if k in t['name']),None)
        if hv=='-':continue
        if hv and hv in OLD:
            OLD[hv]['d']=lg;continue
        m=next(((a,b) for a,b in MM[lg] if a.lower() in t['name'].lower() or norm(a) and norm(a) in norm(t['name'])),None)
        if not m:print('NO META',lg,t['name']);continue
        a,(sh,code,city,mny)=m;MM[lg]=[x for x in MM[lg] if x[0]!=a];mny=float(mny);tid='W-'+lg+'-'+code
        assert tid not in used,tid;used.add(tid)
        ct=CTB.get(lg,{}).get(code,ct0);full=FULL.get(lg,{}).get(a,t['name']);full=full if not full.isupper() else full.title();ar,cap=arena(lg,t['name'],sh,city)
        out.append((t,tid,sh,code,city,mny,ct,full,ar,cap))
    if MM[lg]:print('UNUSED META',lg,[x[0] for x in MM[lg]])
    seen=set()
    for t,tid,sh,code,city,mny,ct,full,ar,cap in out:
        hm=ct if lg in('BNX','LEB','BAL') else home;pay=int(round(pay0*mny*(.94+.12*h(tid+'p'))));bud=int(round(bud0*(.35+.65*mny)*(.94+.12*h(tid+'b')),-1));c1,c2=PAL[int(h(tid+'c')*len(PAL))].split()
        cap0={'CBA':8000,'PBA':12000,'VTB':5500,'BSN':6000}.get(lg,2000)
        team(tid,lg,full,sh,code,city,ct,c1,c2,'',ar or city+' Sports Hall',cap or int(round(cap0*(.6+.4*mny),-2)),pay,bud,'est.',None,[]);d['teams'][-1]['ara']=0 if ar else 1
        cn,by,real=coachname(lg,t,hm);tb=coachtab(lg,t['name'],sh)
        if tb:cn,real=tb,1
        cct=hm
        if not real:
            F_,L_=NAMES[hm if hm in NAMES else 'SRB'];cn=F_[int(h(tid+'cf')*len(F_))]+' '+L_[int(h(tid+'cl')*len(L_))];real=0
        coach(cn,by or 1966+int(h(tid+'cy')*24),cct,tid,int(round(63+lvl*.7+math.log(mny+.2)*3+(h(tid+'co')-.5)*8)),note='' if real else 'Name generated: the league page lists no coach.')
        pl=t['pl']
        if t['src']=='nw':
            pl=[p for p in pl if (p['r'] or 0)] + [p for p in pl if not p['r']]
            pl=sorted(pl,key=lambda p:-(p['r'][0]*p['r'][1] if p['r'] else 0))[:15 if lg!='NKL' else 14]
        else:pl=pl[:19]
        n=0
        for z,p in enumerate(pl):
            f,l=p['f'],p['l']
            if not l:
                w=(p.get('n') or '').split()
                if lg in('CBA',) and len(w)>1 and (ctn(p['ct']) in('CHN','')):f,l=' '.join(w[1:]),w[0]
                else:f,l=' '.join(w[:-1]),w[-1] if w else ''
                if w and re.fullmatch(r'(?i)jr\.?|sr\.?|ii|iii|iv',w[-1]) and len(w)>2:f,l=' '.join(w[:-2]),' '.join(w[-2:])
            if not l:continue
            if ',' in f+l:z_=[x.strip() for x in (f+' '+l).split(',')];f,l=z_[1],z_[0]
            l=re.sub(r' ?\(.*?\)','',l) or l
            f,l=f.strip(),re.sub(r'\bIii\b','III',re.sub(r'\bIv\b','IV',re.sub(r'\bIi\b','II',l.strip())));k=lg+'|'+f+' '+l;nn=norm(f)+' '+norm(l)
            ct_=ctn(p['ct']) if ctn(p['ct']) and not (lg in('IBL','NZB') and ctn(p['ct'])==hm) else guess(f,l,hm);R=p.get('r');est=0;born=p['born'] if re.fullmatch(r'\d{4}-\d\d-\d\d',p['born'] or '') and 1980<int(p['born'][:4])<2012 else ''
            if lg=='GSL' and ct_=='USA':f,l=[re.sub(r'(?<=[bcdfghjklmnpqrstvwxyz])i$','',x) for x in(f,l)];nn=norm(f)+' '+norm(l)
            q=allnames.get(nn)
            if q and (not born or q[3][:4]==born[:4]):
                if not q[8] and not (q[19] or {}).get('sc'):  # was a free agent in the game: he is signed here now
                    q[8]=tid;q[9]=str(p['nr']);q[17]=2027;q[16]=wage(q[10],27);kn+=1;n+=1
                else:merged+=1
                continue
            if nn in seen:continue
            seen.add(nn)
            if not born:born=dobest(k,R);est=1
            ht=p['ht'] or 0;pos=p['pos']
            if t['src']=='wk':
                ps=(pos or '').upper().replace(' ','');pi={'PG':0,'SG':1,'SF':2,'PF':3,'C':4,'G':1,'F':3,'GF':2,'G/F':2,'F/G':2,'FC':3,'F/C':3,'C/F':4}.get(ps,1)
                if ps=='G':pi=0 if ht and ht<188 else 2 if ht>=199 else 1
                if ps=='F':pi=2 if ht and ht<202 else 4 if ht>=211 else 3
                pos='PG SG SF PF C'.split()[pi]
            if not ht:ht=int({'PG':187,'SG':193,'SF':199,'PF':204,'C':209}[pos]+(h(k+'h')-.5)*8);est=1
            imp=ct_!=hm
            pid='W'+hashlib.md5((lg+tid+k).encode()).hexdigest()[:9];wt=p['wt'] or ht-104+int((h(k+'w')-.5)*8)
            if t['src']=='wk':
                est=1;ov=int(round(min(78,max(44,rating_wk(lg,p,lvl,k,mny,ct_,hm)))))
                x=add(pid,f,l,born,ht,wt,ct_,pos,tid,p['nr'],[0]*13,lg,lvl,0,imp,est=1);e=ov-x[10];x[10]=ov;age=2026.7-int(born[:4]);gp=max(0,27-age);x[11]=min(90,ov+int(round(gp*(.35+h(pid+'p')*1.25)*(1.3 if age<21 else 1))));x[12]=[max(25,min(97,int(round(a+e)))) for a in x[12]];x[16]=wage(ov,age)
            else:
                r=[0]*13
                if R:
                    r=list(R)+[1];r[0]=int(r[0]);r=[round(v,2) for v in r]
                x=add(pid,f,l,born,ht,wt,ct_,pos,tid,p['nr'],r,lg,lvl,0,imp,est=est)
                if not R:
                    x[10]=max(42,x[10]-2);x[16]=wage(x[10],25)
            if t['src']=='wk' or not R or R[1]*R[0]<25:EST_.add(pid)
            allnames[nn]=x;n+=1;nP+=1
        F_,L_=NAMES[hm if hm in NAMES else ct if ct in NAMES else 'SRB'];z=0
        while n<11:   # too few names published: generated local players at the end of the bench
            z+=1;k=tid+'gen'+str(z);f,l=F_[int(h(k+'f')*len(F_))],L_[int(h(k+'l')*len(L_))];nn=norm(f)+' '+norm(l)
            if nn in allnames or len(f)<2:continue
            pos='PG C SF PF SG'.split()[z%5];ht={'PG':187,'SG':193,'SF':199,'PF':204,'C':209}[pos]+int((h(k)-.5)*8)
            x=add('W'+hashlib.md5(k.encode()).hexdigest()[:9],f,l,'%d-0%d-15'%(2000+int(h(k+'y')*8),1+int(h(k+'m')*8)),ht,ht-104,hm,pos,tid,str(4+z*7%60),[0]*13,lg,lvl-1,0,0,est=1);x[19]['gen']=1;EST_.add(x[0]);allnames[nn]=x;n+=1;GEN.append(k)
        settle(tid,pay)
        for x in d['players']:
            if x[8]==tid:x[16]=min(x[16],int(max(30,wage(x[10],27)*2.4)))
        MADE.append((lg,sh,n,pay,bud))
# players without statistics: the shape of a real player with statistics at the same position and a similar level, so that they play like basketball players
REAL=[p for p in d['players'] if p[0][0]=='W' and p[0] not in EST_ and p[13]>6 or p[0][0] in 'EUB' and p[8]]
BY_=collections.defaultdict(list)
for p in REAL:BY_[p[7]].append(p)
for v in BY_.values():v.sort(key=lambda p:p[10])
import bisect
for p in d['players']:
    if p[0] in EST_:
        v=BY_[p[7]];i=bisect.bisect_left([q[10] for q in v],p[10]);w=v[max(0,i-18):i+18];q=w[int(h(p[0]+'shape')*len(w))];e=p[10]-q[10]
        p[12]=[max(25,min(97,int(round(z+e+(h(p[0]+'n'+str(j))-.5)*7)))) for j,z in enumerate(q[12])];p[13],p[14],p[15]=q[13],q[14],q[15];p[19]['es']=1
print('generated',len(GEN),'players added',nP,'free agents signed',kn,'already at another club',merged,'teams',len(MADE))
# the Russian league and its clubs are left out on purpose; their foreign players become free agents
_X={t['id'] for t in d['teams'] if t['d']=='VTB'}
d['players']=[p for p in d['players'] if p[8] not in _X or p[6] not in('RUS','BLR')]
for p in d['players']:
    if p[8] in _X:p[8]='';p[16]=p[17]=0
d['teams']=[t for t in d['teams'] if t['id'] not in _X];d['coaches']=[c for c in d['coaches'] if c[3] not in _X]
json.dump(d,open(OUT,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for lg in L:
    if lg=='VTB':continue
    ts=[t for t in d['teams'] if t['d']==lg];q=[p for t in ts for p in d['players'] if p[8]==t['id']]
    v=sorted([(round(sum(sorted((p[10] for p in q if p[8]==t['id']),reverse=True)[:9])/9,1),t['sh'],sum(1 for p in q if p[8]==t['id'])) for t in ts],reverse=True);b=sorted(q,key=lambda p:-p[10])[:4];print(lg,len(ts),'avg',round(sum(x[0] for x in v)/len(v),1),v[0],v[-1],'min squad',min(x[2] for x in v),'foreign/club',round(sum(1 for p in q if p[6]!=(L[lg][1]))/len(ts),1),[(p[1]+' '+p[2],p[10],p[16]) for p in b])
