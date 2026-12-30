"""Sponsors, owners, rivalries, merch partners. Sponsor NAMES come from club pages / Wikipedia; every AMOUNT is an estimate (k EUR a year)."""
# slot: name = in the club name, shirt, kit, partner
SP={
'E-ZAL':[('TOPsport','shirt',900,1),('Go3','partner',420,1),('Artea','partner',380,1),('Volkswagen','partner',300,0),('PayPal','partner',300,0),('Puma','kit',350,0)],
'E-PAN':[('AKTOR','name',3500,1),('Pame Stoixima','shirt',2200,1),('Adidas','kit',500,0)],
'E-OLY':[('Superbet','shirt',2400,0),('Nike','kit',700,0)],
'E-ULK':[('Tarfin','name',3000,1),('MSC','partner',900,0),('RAMS','partner',600,1),('Milk Academy','partner',350,1),('EN-EZ','partner',200,1),('YKT Filo','partner',200,1)],
'E-IST':[('Efes Beverage Group','name',9000,1)],
'E-MAD':[('Emirates','shirt',3500,0),('Adidas','kit',1200,0)],
'E-BAR':[('Assistencia Sanitaria','shirt',1600,1),('Nike','kit',1000,0)],
'E-PAM':[('Vitaldin','shirt',500,1),('Hummel','kit',250,0)],
'E-BAS':[('Kosner','name',1500,1),('Kingroyal Media','shirt',500,1),('Macron','kit',200,0)],
'E-MIL':[('EA7 Emporio Armani','name',12000,1)],
'E-VIR':[('Costa Cruises','shirt',900,1),('Adidas','kit',350,0)],
'E-MUN':[('Siegmund','shirt',900,1),('Adidas','kit',500,0)],
'E-TEL':[('Rapyd','name',2200,1),('Adidas','kit',400,0)],
'E-HTA':[('IBI Investment','name',2500,1),('Adidas','kit',350,0)],
'E-PRS':[('OlyBet','shirt',700,0),('Adidas','kit',300,0)],
'E-ASV':[('LDLC','name',1500,1)],
'E-RED':[('Meridian','shirt',1600,1)],
'E-PAR':[('Mozzart','name',2000,1),('Nike','kit',300,0)],
'E-DUB':[],'E-BES':[],
'U-TNF':[('La Laguna','name',500,1)],'U-MAN':[('Kids&Us','name',450,1)],'U-BGS':[('Recoletas Salud','name',500,1),('Inmobiliaria San Pablo','shirt',250,1)],'B-UNI':[('Unicaja','name',3000,1)],'B-UCAM':[('UCAM','name',2500,1)],'B-SBB':[('Surne Seguros','name',600,1)],'B-AJB':[('Asisa','name',600,1)],
'D-896':[('Casademont','name',500,1)],'D-3300':[('FIATC','name',400,1)],'D-3396':[('iLERNA','name',350,1)],'D-3395':[('Leyma','name',300,1),('Estrella Galicia 0,0','shirt',150,1)],'D-924':[('Monbus','name',300,1),('Estrella Galicia 0,0','shirt',150,1)],'D-361':[('Estrella Galicia 0,0','shirt',150,1)],'D-2219':[('MoraBanc','name',700,1)],
'U-LKB':[('7bet','name',300,1),('Norfa','shirt',120,1)],'U-SIA':[('Casino Admiral','shirt',90,1),('Norfa','partner',60,1)],'U-KLA':[('Amberton Hotel Group','shirt',80,1),('7bet','partner',90,1)],'B-JUVE':[('Uniclub Casino','name',120,1),('Norfa','shirt',60,1)],'B-VILN':[('OlyBet','shirt',300,0),('Norfa','partner',90,1)],'D-2466':[('7bet','shirt',70,1)],'D-2150':[('7bet','shirt',70,1)],'D-254':[('Paskolu klubas','name',90,1),('Optibet','shirt',60,1)],'D-244':[('Hipocredit','name',90,1),('Casino Admiral','shirt',60,1)],
'U-JER':[('Midtown Jerusalem','shirt',500,1)],'B-HERZ':[('PenLink','shirt',150,1)],'B-HOLO':[('Maoz Daniel','shirt',150,1)]}
PATCH={'ATL':'Paze','BOS':'Amica','BKN':'Alibaba Group','CHA':'Judi Health','CHI':'Motorola','CLE':'Cleveland-Cliffs','DAL':'Chase Bank','DEN':'Ibotta','DET':'StockX','GS':'IREN','HOU':'Memorial Hermann','IND':'Lucas Oil','LAC':'Visit Rwanda','LAL':'Albert','MEM':'Robinhood','MIA':'Robinhood','MIL':'Uline','MIN':'Sezzle','NO':'NewAge Products','NY':'Experience Abu Dhabi','OKC':"Love's",'ORL':'Walt Disney World','PHI':'Bloom Energy','PHX':'Paze','SAC':'Sutter Health','SA':'Ledger','TOR':'Sun Life','UTAH':'HealthEquity'}
PMONEY={'LAL':28000,'GS':26000,'NY':24000,'BKN':16000,'PHX':15000,'BOS':15000,'DAL':15000,'CHI':14000}
# owner: name, style (volcanic, ambitious, reserved, corporate, members, family, patron, hands-on), note
OW={
'E-PAN':('Dimitris Giannakopoulos','volcanic','Outspoken and emotional. Fined by the EuroLeague several times for public statements about Olympiacos games and referees (BasketNews). Spends big, expects titles.'),
'E-OLY':('Panagiotis and Giorgos Angelopoulos','ambitious','Brothers who have funded the club for two decades. Deep, public hostility with the Panathinaikos ownership.'),
'E-ZAL':('Paulius Motiejunas and Tesonet (Tomas Okmanas)','reserved','Calm, business-minded and patient. Motiejunas holds 55 percent, Tesonet 45. Problems are handled in private.'),
'E-MIL':('Armani Foundation','corporate','The Armani Group put EUR 21.6M of sponsorship into the club in 2024 (BasketNews). Quiet, demanding about image.'),
'E-VIR':('Massimo Zanetti','patron','Has said publicly that he is open to selling the club (BasketNews). Watches the budget.'),
'E-HTA':('Ofer Yannay','volcanic','Very active on social media, comments on players and rivals in public, spends heavily.'),
'E-TEL':('Oudi Recanati, Shimon Mizrahi and partners','family','A long-standing group led for decades by chairman Shimon Mizrahi.'),
'E-MAD':('Club members, president Florentino Perez','members','A members-owned giant. Winning is the minimum.'),
'E-BAR':('Club members, president Joan Laporta','members','Members-owned with a tight wage policy across all sections.'),
'E-BAS':('Jose Antonio Querejeta','reserved','Majority owner for decades. Known for buying low, selling high.'),
'E-PAM':('Juan Roig','patron','Supermarket owner who built the Roig Arena. Values effort, stability and the academy.'),
'E-IST':('Anadolu Group, president Tuncay Ozilhan','corporate','Company-backed, stable and patient.'),
'E-ULK':('Club members, president Aziz Yildirim','members','A huge fan base and strong pressure from it.'),
'E-BES':('Club members, president Serdal Adali','members','Passionate support and limited patience.'),
'E-RED':('Club assembly, president Zeljko Drcelic','members','Pressure from the stands every week.'),
'E-PAR':('Club assembly, president Ostoja Mijailovic','members','Biggest crowds in Europe, and the emotions that go with them.'),
'E-MUN':('FC Bayern Munich, president Herbert Hainer','corporate','Football parent club, strict financial discipline.'),
'E-PRS':('Paris Basketball Investments, president David Kahn','ambitious','American investors building a brand from nothing.'),
'E-ASV':('Tony Parker and investors','hands-on','A former star who knows the game and gets involved.'),
'E-DUB':('Dubai Basketball ownership group','ambitious','New project with money and a hurry to win.'),
'U-JER':('Matan Adelson','ambitious','Young owner with serious resources.')}
NOW={'ATL':('Tony Ressler','corporate'),'BOS':('William Chisholm','corporate'),'BKN':('Joe Tsai','ambitious'),'CHA':('Gabe Plotkin and Rick Schnall','corporate'),'CHI':('Jerry Reinsdorf','reserved'),'CLE':('Dan Gilbert','hands-on'),'DAL':('Miriam Adelson and Patrick Dumont','corporate'),'DEN':('Ann Walton Kroenke','reserved'),'DET':('Tom Gores','corporate'),'GS':('Joe Lacob','ambitious'),'HOU':('Tilman Fertitta','hands-on'),'IND':('Herbert Simon','reserved'),'LAC':('Steve Ballmer','ambitious'),'LAL':('Mark Walter','ambitious'),'MEM':('Robert Pera','reserved'),'MIA':('Micky Arison','reserved'),'MIL':('Wes Edens, Jimmy and Dee Haslam','corporate'),'MIN':('Marc Lore and Alex Rodriguez','ambitious'),'NO':('Gayle Benson','reserved'),'NY':('James Dolan','hands-on'),'OKC':('Clay Bennett','reserved'),'ORL':('Dan DeVos','family'),'PHI':('Josh Harris and David Blitzer','corporate'),'PHX':('Mat Ishbia','hands-on'),'POR':('Tom Dundon','hands-on'),'SAC':('Vivek Ranadive','hands-on'),'SA':('Peter J. Holt','family'),'TOR':('Rogers Communications and Larry Tanenbaum','corporate'),'UTAH':('Ryan Smith','ambitious'),'WSH':('Ted Leonsis','corporate')}
NAR={'DAL':('American Airlines Center',19200),'DEN':('Ball Arena',19520),'BKN':('Barclays Center',17732),'WSH':('Capital One Arena',20333),'GS':('Chase Center',18064),'LAL':('Crypto.com Arena',18997),'UTAH':('Delta Center',18306),'MEM':('FedExForum',17794),'MIL':('Fiserv Forum',17341),'SA':('Frost Bank Center',18354),'IND':('Gainbridge Fieldhouse',17923),'SAC':('Golden 1 Center',17611),'LAC':('Intuit Dome',18000),'MIA':('Kaseya Center',19600),'ORL':('Kia Center',18846),'DET':('Little Caesars Arena',20332),'NY':('Madison Square Garden',19812),'POR':('Moda Center',19411),'BOS':('TD Garden',19156),'CHI':('United Center',20917),'CLE':('Rocket Arena',19432),'HOU':('Toyota Center',18055),'ATL':('State Farm Arena',17044),'MIN':('Target Center',18978),'NO':('Smoothie King Center',16867),'OKC':('Paycom Center',18203),'PHI':('Xfinity Mobile Arena',20478),'PHX':('Mortgage Matchup Center',17071),'TOR':('Scotiabank Arena',19800),'CHA':('Spectrum Center',19077)}
# rivalry: a, b, heat 0-100, name, owners' relation
RIV=[('E-PAN','E-OLY',100,'Derby of the Eternal Enemies','hostile'),('E-RED','E-PAR',98,'Eternal Derby','cold'),('E-ZAL','B-VILN',88,'Zalgiris and Rytas','polite'),('E-TEL','E-HTA',92,'Tel Aviv derby','hostile'),('E-MAD','E-BAR',90,'El Clasico','cold'),('E-ULK','E-BES',78,'Istanbul derby','cold'),('E-ULK','B-GSM',90,'Intercontinental derby','hostile'),('E-BES','B-GSM',78,'Istanbul derby','cold'),('E-ULK','E-IST',70,'Istanbul rivalry','polite'),('E-MIL','E-VIR',75,'Milano and Virtus','polite'),('E-ASV','E-PRS',58,'Lyon and Paris','polite'),('U-ARI','U-PAO',90,'Thessaloniki derby','cold'),('E-PAN','B-AEK',62,'Athens derby','cold'),('E-OLY','B-AEK',62,'Athens derby','cold'),('E-MUN','B-ALBA',72,'Bayern and ALBA','polite'),('E-BAS','B-SBB',66,'Basque derby','polite'),('E-BAR','B-AJB',66,'Catalan derby','polite'),('U-JER','E-TEL',72,'Jerusalem and Maccabi','cold'),('U-JER','E-HTA',70,'Battle of the Hapoels','cold'),('U-MRO','U-BCR',60,'Rome derby','polite'),('U-KLA','E-ZAL',50,'Klaipeda and Kaunas','polite'),('U-LKB','B-VILN',45,'Panevezys and Vilnius','polite'),('B-CIB','D-721',66,'Croatian classic','cold'),('U-BUD','D-3487',55,'Podgorica derby','cold'),('E-DUB','E-RED',40,'ABA newcomers','cold'),('E-DUB','E-PAR',42,'ABA newcomers','cold'),('E-HTA','E-PAN',45,'Owners’ war of words','hostile'),
('N-LAL','N-BOS',92,'Lakers and Celtics','cold'),('N-LAL','N-LAC',70,'Los Angeles derby','cold'),('N-NY','N-BOS',72,'Knicks and Celtics','polite'),('N-NY','N-BKN',62,'New York derby','polite'),('N-NY','N-MIA',62,'Knicks and Heat','polite'),('N-NY','N-IND',66,'Knicks and Pacers','cold'),('N-BOS','N-PHI',74,'Celtics and Sixers','polite'),('N-GS','N-LAL',66,'California rivalry','polite'),('N-GS','N-CLE',55,'Finals rivalry','polite'),('N-GS','N-HOU',60,'Warriors and Rockets','cold'),('N-DAL','N-SA',68,'Texas derby','polite'),('N-DAL','N-HOU',60,'Texas derby','polite'),('N-SA','N-OKC',62,'Spurs and Thunder','polite'),('N-CHI','N-DET',62,'Bulls and Pistons','polite'),('N-MIL','N-CHI',50,'Midwest rivalry','polite'),('N-DEN','N-MIN',62,'Nuggets and Timberwolves','polite'),('N-DAL','N-PHX',52,'Mavericks and Suns','cold'),('N-PHX','N-LAL',48,'Pacific rivalry','polite')]
# merch partners: real past collaborations for Zalgiris; the game's other labels are invented
COL={'E-ZAL':[('Akieron','designer','Lithuanian designer label, worked on the club’s casual line'),('Maison Beast','street','Tallinn streetwear label, did a real lifestyle collection with the club'),('OG Version','music','Rapper behind the “Timeless” collection')]}
