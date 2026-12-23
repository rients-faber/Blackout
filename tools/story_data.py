"""The content of the story PDF of BLACKOUT (in Dutch).

SPOILERS: this file tells the whole story.

FIELDS   every picture of the game in game order; its number is its place in
         the list: (key, room, pic, part, title, caption). The image is
         tools/story_shots/<key>.png (a ScummVM screenshot) if it is there,
         else src/pic/<pic> as drawn (tools/story_scenes.py).
CHAPTERS the story: (kicker, title, lead, blocks); CAST the gallery."""

PARTS = ["Proloog", "Dag 1", "Dag 2", "Dag 3", "Dag 4", "Dag 5", "Dag 6", "Dag 7",
         "De twee eindes", "Dag 90"]

FIELDS = []


def _p(part, room, rows):
    for key, pic, title, caption in rows:
        FIELDS.append((key, room, pic, part, title, caption))


# ---- proloog
_p(0, 1, [
    ("p1", 1, "De aarde", "Nacht. Miljoenen lampjes."),
    ("p101", 101, "Dichterbij", "De continenten in licht."),
    ("p104", 104, "Het continent", "Nog verder ingezoomd."),
    ("p201", 201, "De stad", "Ergens is iemand al te laat voor het werk."),
    ("p2", 2, "De straat", "Het flatgebouw, derde verdieping."),
    ("p102", 102, "Het raam", "Appartement 3A."),
    ("p103", 103, "06:12", "Koffie, toast, een ei."),
    ("dark_kitchen", 103, "Stroomuitval", "\u201cOh, come on.\u201d"),
    ("dark_window", 102, "Het donkere raam", "Weer terug naar buiten."),
    ("dark_street", 2, "Het donkere gebouw", "Geen raam meer verlicht."),
    ("dark_city", 201, "De donkere stad", "De wijk en de hele stad."),
    ("dark_land", 104, "Het licht trekt weg", "Stuk voor stuk gaat het uit."),
    ("dark_earth", 101, "Een zwarte planeet", "En daarna de rest."),
    ("title", 1, "Titelscherm", "Elke letter een haperende lamp."),
])
# ---- dag 1
_p(1, 2, [("p202", 202, "Dag 1", "It'll Be Back Soon.")])
_p(1, 3, [("p3", 3, "Appartement 3A", "Keuken en woonkamer in pyjama."),
          ("p203", 203, "3A tegen de avond", "Niets geeft nog licht.")])
_p(1, 4, [("p4", 4, "Slaapkamer en badkamer", "Kast, verbanddoos en de oude radio."),
          ("p204", 204, "Slaapkamer in de avond", "Het wordt snel donker.")])
_p(1, 5, [("p205", 205, "Uit het raam: ochtend", "Verkeerslichten uit."),
          ("p5", 5, "Uit het raam: middag", "Alles staat vast."),
          ("p105", 105, "Uit het raam: avond", "De oude drukkerij brandt.")])
_p(1, 6, [("p6", 6, "De nacht", "Eli roept. Twee knallen."),
          ("p106", 106, "Eerste licht", "Er moet water en eten komen.")])
# ---- dag 2
_p(2, 7, [("p107", 107, "Dag 2", "Two Survivors."),
          ("p7", 7, "De galerij", "De deur van 3B hangt open.")])
_p(2, 8, [("p8", 8, "Appartement 3B", "Eli, en Murphy naast hem.")])
_p(2, 9, [("p9", 9, "De straat", "Een vrouw met een kar, een man die roept.")])
_p(2, 10, [("p10", 10, "De avenue", "Een vermoeide agent en een vechtpartij.")])
_p(2, 11, [("p11", 11, "De supermarkt", "Lege schappen, en Murphy's neus.")])
_p(2, 12, [("p12", 12, "Personeelsruimte, donker", "Zonder zaklamp zie je niets."),
           ("p112", 112, "Met de zaklamp", "Bezem, chocolade, batterijen, water.")])
_p(2, 13, [("p13", 13, "Het laadperron", "Er komen geen vrachtwagens meer.")])
# ---- dag 3
_p(3, 14, [("p114", 114, "Dag 3", "No Way Out."),
           ("p14", 14, "De noordelijke haven", "Ana, de tankwagen en de rij.")])
_p(3, 15, [("p15", 15, "De kade", "De rivier is vervuild.")])
_p(3, 16, [("p16", 16, "De grote brug", "Een gewapende groep int tol.")])
_p(3, 17, [("p17", 17, "Onder de brug", "Een gesloten hek en een kabelkoker.")])
_p(3, 18, [("p18", 18, "Het botenhuis", "De roeiboot TUESDAY.")])
_p(3, 19, [("p19", 19, "Het gat", "Twee planken ingedrukt."),
           ("p119", 119, "Opgelapt", "Een stuk zeildoek erover."),
           ("p219", 219, "Geteerd", "Zwart, lelijk en bijna waterdicht.")])
_p(3, 20, [("p20", 20, "De oversteek", "De stad brandt achter je.")])
_p(3, 21, [("p21", 21, "De overkant", "De boot als dak.")])
# ---- dag 4
_p(4, 22, [("p122", 122, "Dag 4", "The Other Side."),
           ("p22", 22, "De oever bij eerste licht", "De crackers zijn gestolen.")])
_p(4, 23, [("p23", 23, "De ondergelopen weg", "Over de daken van de auto's.")])
_p(4, 24, [("p24", 24, "De ambulance", "Een nooddeken en het logboek.")])
_p(4, 25, [("p25", 25, "Pump Lane", "Krijtkruisen en een verdachte pomp.")])
_p(4, 26, [("p26", 26, "De oude spoorlijn", "MEDIC HELP - HILLTOP.")])
_p(4, 27, [("p27", 27, "Langs de rails: avond", "Murphy in de draagdoek."),
           ("p127", 127, "Langs de rails: nacht", "Nergens een raam of een gloed."),
           ("p227", 227, "Eerste licht", "Een heuvel en \u00e9\u00e9n kaars.")])
# ---- dag 5
_p(5, 28, [("p128", 128, "Dag 5", "A Little Kindness."),
           ("p28", 28, "De praktijk op de heuvel", "Hilltop Veterinary.")])
_p(5, 29, [("p29", 29, "De behandelkamer", "Dokter Vale haalt de doorn eruit.")])
_p(5, 30, [("p30", 30, "Het erf", "De handpomp moet worden aangegoten.")])
_p(5, 31, [("p31", 31, "De stal", "Honden, geiten, konijnen en een kat.")])
_p(5, 32, [("p32", 32, "De keuken", "Soep, brood en de sleutel van de molen.")])
_p(5, 33, [("p33", 33, "De weg het dal in", "Waar de elzen beginnen, staat de molen.")])
# ---- dag 6
_p(6, 34, [("p134", 134, "Dag 6", "What Comes After Tomorrow?"),
           ("p34", 34, "De weg door het dal", "Geen vliegtuigen, geen motoren.")])
_p(6, 35, [("p35", 35, "De volkstuinen", "TAKE A SHARE. PLANT TWO."),
           ("p135", 135, "Het hek open", "Binnen liggen de tuintjes.")])
_p(6, 36, [("p36", 36, "De tuinen", "Schuur, regenton en drie bedden.")])
_p(6, 37, [("p37", 37, "De hoek met de appelboom", "Murphy ruikt iets onder de kisten."),
           ("p137", 137, "De voorraadbus", "Haver, een houten tandwiel en een briefje.")])
_p(6, 38, [("p38", 38, "De beek", "De brug is weg; er ligt een plank."),
           ("p138", 138, "De plank ligt", "Aan de overkant rookt een schoorsteen.")])
_p(6, 39, [("p39", 39, "Langs de rivier", "Een middag op wandeltempo."),
           ("p139", 139, "De molen in zicht", "Murphy rent vooruit.")])
# ---- dag 7
_p(7, 40, [("p240", 240, "Dag 7", "Alder Mill."),
           ("p40", 40, "Alder Mill", "Het rad staat stil.")])
_p(7, 41, [("p41", 41, "In de molen", "De kapotte tand in het grote wiel.")])
_p(7, 42, [("p42", 42, "Molengoot en sluis", "Water, voorzichtig.")])
_p(7, 43, [("p43", 43, "De molenaarskeuken", "Voerbak, foto, haver en een mand.")])
_p(7, 44, [("p44", 44, "Bij lamplicht", "E\u00e9n brokje op je schoen.")])
# ---- eindes
_p(8, 46, [("p246", 246, "Einde A", "A Place Called Home."),
           ("p46", 46, "Het dak", "Samen repareren."),
           ("p146", 146, "De moestuin", "Flour, eggs, nails, news.")])
_p(8, 47, [("p247", 247, "Einde B", "A Seat at the Table."),
           ("p47", 47, "De eerste zak graan", "Vale en Ana komen aan."),
           ("p147", 147, "Tegen de winter", "Twintig stoelen rond de tafel.")])
# ---- dag 90
_p(9, 48, [("p248", 248, "Dag 90", "Drie maanden later."),
           ("p48", 48, "De molen aan het werk", "Rook, brood en mensen."),
           ("p148", 148, "Het beeld dooft", "\u201cWe've got work to do.\u201d")])
_p(9, 49, [("p49", 49, "Slotkaart", "The grid never came back. The mill did.")])


CHAPTERS = [
    ("PROLOOG", "The Last Morning",
     "De aarde bij nacht, overal licht. We zakken naar een grote stad, een straat, een raam: "
     "appartement 3A, 06:12.",
     ["Mitchell, 35, staat in een paars T-shirt, geruite pyjamabroek en gele pantoffels in de "
      "keuken. De koffie pruttelt, het brood staat in de rooster, een ei ligt in de pan. Het is "
      "een heel gewone dag.",
      ["p103", "dark_kitchen"],
      "Dan valt alles uit. \u201cOh, come on.\u201d We gaan dezelfde weg terug: het raam, het "
      "gebouw, de straat, de stad. Daarna gaan over de hele wereld de lichtjes uit, tot de planeet "
      "zwart is. Letter voor letter, als haperende lampen, verschijnt BLACKOUT.",
      ["dark_earth", "title"]]),
    ("DAG 1", "It'll Be Back Soon",
     "Mitchell gaat uit van een gewone storing. Het komt zo terug. Dat doet het altijd.",
     ["Licht, koffiezetter, koelkast: niets. De telefoon heeft eerst nog twee streepjes, dan "
      "\u201cnetwork busy\u201d, dan niets. Wachten maakt van een uur een ochtend en van een "
      "ochtend een middag. De kraan loopt steeds dunner, de koelkast wordt warm, buiten staat "
      "alles vast.",
      ["p3", "p205"],
      "Dan toch maar wat spullen, voor het geval dat: de oude rugzak, een fles water, crackers, de "
      "zaklamp, de telefoon, de verbanddoos en de oude radio van zijn vader, op batterijen uit de "
      "draadloze muis. Een noodzender zegt dat dit geen plaatselijke storing is: het net ligt "
      "plat over het hele continent, andere landen melden hetzelfde, en niemand weet hoe lang het "
      "duurt.",
      ["p105", "p6"],
      "Tegen de avond klinken sirenes, geschreeuw en knallen; een blok verderop brandt de oude "
      "drukkerij. In de nacht roept buurman Eli uit 3B om hulp. Twee knallen. Stilte. Mitchells "
      "hand gaat naar de ketting en weer terug. Hij blijft tot het licht wordt met zijn rug tegen "
      "de deur zitten. Dan is er bijna geen water en eten meer: hij moet naar buiten."]),
    ("DAG 2", "Two Survivors",
     "De deur van 3B hangt aan \u00e9\u00e9n scharnier.",
     ["Eli ligt dood op het kleed. Tegen zijn schouder zit Murphy, zijn kleine terri\u00ebr met de "
      "rode halsdoek, en die gaat niet weg. Pas als Mitchell knielt en zijn naam roept, staat "
      "Murphy op en duwt zijn kop onder Mitchells hand. \u201cCome on, buddy. I guess it's just "
      "you and me now.\u201d Wie wil, legt nog een deken over Eli.",
      ["p8", "p9"],
      "Buiten is de stad nauwelijks te herkennen: botsingen op het kruispunt, een man die steeds "
      "\u201cRUTH!\u201d roept, mensen met volle karren. Een agent die al de hele nacht op is, kan "
      "niemand helpen. Twee mannen vechten om een kar, en \u00e9\u00e9n heeft een mes.",
      ["p10", "p11"],
      "De supermarkt is leeg, op het oog. Murphy vindt wat anderen misten: vier blikken onder een "
      "omgevallen stelling (met de bezemsteel eruit te vissen) en een zak hondenvoer. In de "
      "donkere personeelsruimte: chocolade, reservebatterijen en een verzegelde fles water. De "
      "gekoelde spullen zijn niet meer te vertrouwen.",
      ["p112", "p13"],
      "'s Avonds op het laadperron dringt het door: deze schappen worden nooit meer gevuld. "
      "De stad kan hen niet in leven houden. Morgen zoeken ze een weg eruit."]),
    ("DAG 3", "No Way Out",
     "Naar de noordelijke haven, waar vrijwilligers nog water uitdelen.",
     ["De rij is uren lang. Onder een afdak probeert verpleegkundige Ana met een stervende radio "
      "de medische posten te bereiken. Mitchell geeft haar de reservebatterijen, en zij laat Luis "
      "zijn fles vullen bij een van de laatste tankwagens.",
      ["p14", "p15"],
      "Op de kade staat het rioolgemaal stil en is de rivier bruin. Mitchell geeft Murphy water uit "
      "zijn hand. Ergens rond de derde handvol is het niet meer de hond van een ander. En hij "
      "vindt een signaal: twee korte fluittonen, en Murphy komt.",
      ["p16", "p17"],
      "De brug naar het platteland is bezet door gewapende mannen. Een gezin moet zijn laatste eten "
      "afstaan; ergens klinkt een schot. Wie wil, geeft het meisje de chocolade. Onder de brug "
      "zit een hek: Murphy kruipt door een kabelkoker en trekt, op het fluitsignaal, aan de riem "
      "die de klink optilt.",
      ["p18", "p219"],
      "In het botenhuis ligt de roeiboot TUESDAY met een gat in haar zij. Zeildoek, spijkertjes, "
      "teer en de riemen van de balken, en dan de rivier op, in het donker, met Murphy op de "
      "voorplecht. Midden op de stroom komt een half gezonken motorboot recht op hen af: "
      "wegduwen of hard roeien, en daarna hozen.",
      ["p20", "p21"],
      "Ze slapen onder de omgekeerde boot, na bonen uit blik en het verzegelde water. Aan de "
      "overkant brandt de stad. Murphy slaapt al voor de wacht goed en wel begonnen is."]),
    ("DAG 4", "The Other Side",
     "'s Morgens zijn de crackers weg, er staan vreemde laarsafdrukken, en Murphy loopt mank.",
     ["De weg staat vol bruin water. Mitchell tilt Murphy onder zijn arm en klimt over de daken "
      "van de gestrande auto's. In een verlaten ambulance liggen een nooddeken en het logboek: in "
      "Pump Lane zijn mensen ernstig ziek. In de marge: \u201cTHE PUMP? TELL THEM NOT TO DRINK "
      "IT.\u201d",
      ["p23", "p24"],
      "In Pump Lane staan krijtkruisen en turfstreepjes op de deuren. Een oude man aan een "
      "bovenraam hoort van Mitchell dat de pomp de oorzaak is. Zijn vrouw heeft niets meer te "
      "drinken: Mitchell kan de helft van zijn water in de kan aan de waslijn gieten en met krijt "
      "een waarschuwing op de pomp schrijven.",
      ["p25", "p26"],
      "Bij de oude spoorlijn kan Murphy niet meer. Mitchell knoopt van de nooddeken een draagdoek. "
      "Op een goederenwagon staat met krijt dat er medische hulp is op de heuveltop. Ze lopen de "
      "hele nacht.",
      ["p127", "p227"]]),
    ("DAG 5", "A Little Kindness",
     "Bij zonsopgang: een wit huis met een rood dak. Een dierenartsenpraktijk. \u201cWell, at "
     "least one of us has health insurance.\u201d",
     ["Dokter Vale trekt een sleedoorn uit Murphy's poot terwijl Mitchell hem vasthoudt en aan de "
      "praat houdt. De helft van zijn verbandmiddelen blijft bij haar. Murphy slaapt op Mitchells "
      "jas; Mitchell gaat aan het werk.",
      ["p28", "p29"],
      "De handpomp op het erf moet eerst water uit de regenton krijgen voor hij zelf water geeft. "
      "In de stal wachten Bo, Pip, twee geiten, konijnen, een kat, en een grote grijze hond zonder "
      "naam die niemand vertrouwt, tot Mitchell rustig bij hem gaat zitten.",
      ["p30", "p31"],
      "In de keuken is er soep en vers brood, en Vale vult de zak hondenvoer. Ze vertelt over "
      "Alder Mill, de watermolen van haar broer, die naar de stad is gegaan om te helpen. De molen "
      "draait op water; wie hem aan de praat krijgt, kan weer graan malen. Ze geeft Mitchell de "
      "sleutel. Voor het eerst loopt hij ergens naartoe in plaats van ervandaan. 's Morgens komt "
      "Murphy op vier poten naar buiten.",
      ["p32", "p33"]]),
    ("DAG 6", "What Comes After Tomorrow?",
     "Het dal is stil. Geen vliegtuigen, geen verkeer: wind, vogels en hun eigen stappen.",
     ["Bij de volkstuinen staat op een oude deur: \u201cTAKE A SHARE. PLANT TWO.\u201d Mitchell "
      "neemt zijn deel, vindt zakjes zaad en plant twee rijen: het eerste in zes dagen dat over "
      "later gaat.",
      ["p35", "p36"],
      "Murphy krabt aan een stapel appelkisten. Eronder zit een dichtgeplakte voorraadbus met "
      "haver, een handgemaakt houten tandwiel en een briefje: de reserve voor Alder Mill.",
      ["p37", "p137"],
      "Verderop is de voetbrug weg; een steigerplank doet het ook. Van de boerderij aan de overkant "
      "komt iemand op de veranda, die terugzwaait als je zwaait. Tegen de avond ligt de molen "
      "beneden tussen de bomen, en Murphy is al weg.",
      ["p138", "p139"]]),
    ("DAG 7", "Alder Mill",
     "Stenen muren, een dak met gaten, een stilstaand rad. Murphy weet precies waar de deur is.",
     ["Met Vale's sleutel gaat de molen open. De aantekeningen van de molenaar wijzen de weg: de "
      "afgebroken tand eruit slaan, het tandwiel uit de volkstuin erin, de rem eraf, de sluis "
      "smeren, de takken uit de goot en dan het water voorzichtig binnenlaten.",
      ["p41", "p42"],
      "Het rad kraakt en begint te draaien. Na een week waarin alles stilviel, heeft Mitchell iets "
      "aan de gang gekregen.",
      "In het huis valt uit de kast, achter een geëmailleerde voerbak, een foto: dokter Vale bij "
      "het waterrad, en naast haar Eli met een puppy in zijn handen. Murphy. \u201cSo that's how "
      "you knew the way.\u201d",
      ["p43", "p44"],
      "Haver op het vuur, met het laatste schone water, en een mand met een deken. Murphy neemt "
      "\u00e9\u00e9n brokje uit zijn bak en legt het op Mitchells schoen. Voor het eerst in zeven "
      "dagen voelen ze zich veilig. Op tafel ligt een briefje van Vale: \u201cCan you mill for the "
      "families downriver?\u201d Er staan vier stoelen, drie leeg."]),
    ("HET EINDE, KEUZE A: TRADE", "A Place Called Home",
     "Mitchell houdt de molen draaiende en maalt voor wie graan brengt, in ruil voor hulp.",
     ["Twee mannen die verstand hebben van daken brengen leien en een ladder. Boeren brengen tarwe "
      "en haver, anderen gereedschap, water en zaaigoed. Achter het huis komt een moestuin. Alder "
      "Mill wordt een kleine plek waar meel, eieren, spijkers en nieuws van eigenaar wisselen.",
      ["p46", "p146"]]),
    ("HET EINDE, KEUZE B: SHARE", "A Seat at the Table",
     "Mitchell opent de keuken voor iedereen, samen met Vale en Ana.",
     ["Vale komt als eerste, met een zak graan op haar schouder. Ana komt van de rivierweg met "
      "twaalf kommen. Iedereen brengt wat die kan, en tegen de winter staan er twintig stoelen rond "
      "de tafel; sommige zijn kisten. Murphy kent ze allemaal.",
      ["p47", "p147"],
      "Beide keuzes zijn goed en leveren evenveel punten op."]),
    ("DAG 90", "Come on, Murph",
     "Drie maanden later. De stroom is nooit teruggekomen.",
     ["De grote steden liggen grotendeels stil en veel mensen zijn er niet meer, maar overal "
      "beginnen kleine groepen opnieuw. Bij Alder Mill draait het rad, er komt rook uit de "
      "schoorsteen, er wordt brood gebakken en op het land gewerkt.",
      "Mitchell staat voor de molen met een baard, een versleten jas en ruwe handen, en denkt aan "
      "de ochtend waarop zijn grootste probleem een halfgebakken ei was. Twee korte fluittonen. "
      "Murphy springt overeind. \u201cCome on, Murph. We've got work to do.\u201d",
      ["p48", "p49"]]),
]


def c(v, lp=0, cl=0):
    return (v, lp, cl)


def p(n, x0, y0, x1, y1):
    return ("pic", n, x0, y0, x1, y1)


CAST = [
    ("Mitchell", [
        ("Mitchell, dag 1", "35, appartement 3A, geen held. Paars T-shirt, pyjamabroek, gele "
         "pantoffels.", [c(0, 2), c(0, 0), c(0, 3)]),
        ("Mitchell, onderweg", "Spijkerbroek, groengrijze jas, sneakers en de oude rugzak.",
         [c(1, 2), c(1, 0), c(1, 3)]),
        ("Met Murphy in de draagdoek", "Dag 4 en 5: de nooddeken als draagdoek.",
         [c(2, 2), c(2, 0), c(2, 3)]),
        ("Houdingen", "Knielen, zitten, liggen en fluiten.",
         [c(72, 0), c(72, 2), c(72, 3), c(72, 4, 1)]),
        ("Nachtlopen en aan tafel", "Als silhouet langs de rails, en aan de tafel in de molen.",
         [c(92), c(157)]),
        ("Mitchell, dag 90", "Baard, versleten kleren, ruwe handen.",
         [c(158, 2), c(158, 0), c(158, 3)]),
    ]),
    ("Murphy", [
        ("Murphy", "Kleine ruwharige terri\u00ebr, zwart en tan, rode halsdoek. Eli's hond, later "
         "Mitchells beste vriend.", [c(74, 0), c(74, 2), c(74, 3)]),
        ("Murphy's houdingen", "Zitten, liggen, snuffelen en slapen.",
         [c(73, 0), c(73, 2), c(73, 4)]),
    ]),
    ("De mensen", [
        ("Eli", "De buurman uit 3B. Op de foto, jaren eerder, houdt hij de puppy Murphy vast.",
         [p(8, 77, 127, 104, 142)]),
        ("De vrouw met de kar", "Houdt ieders handen in de gaten.", [c(23, 0, 1)]),
        ("De man die roept", "Zoekt Ruth, met haar grijze jas.", [c(23, 1)]),
        ("De agent", "Zes kogels, en die houdt hij.", [c(24, 0)]),
        ("Twee mannen om een kar", "De rode heeft een keukenmes.", [c(24, 2)]),
        ("Ana", "Verpleegkundige in de haven. Komt in einde B terug met twaalf kommen.",
         [c(40, 0), c(40, 1), c(160, 2)]),
        ("Luis", "Bewaakt de kraan van de tankwagen.", [c(41, 0)]),
        ("De rij", "Vier uur wachten op water.", [p(14, 45, 76, 114, 112)]),
        ("Het gezin", "Vader, moeder en een meisje, beroofd op de brug.", [c(42, 1)]),
        ("De gewapende groep", "Geen uniformen, geen toespraken.", [p(16, 38, 76, 122, 108)]),
        ("De oude man", "Aan het raam van nummer 14 in Pump Lane.", [c(90, 1), c(90, 1, 1)]),
        ("Dokter Vale", "Dierenarts op de heuvel; helpt mensen en dieren.",
         [c(110, 0), c(110, 2), c(159, 2)]),
    ]),
    ("Helpers bij de molen", [
        ("De boer en de dakdekkers", "Brengen graan, leien en een ladder.",
         [c(161, 1), c(164, 0), c(164, 1)]),
        ("Buren", "Uit het hele dal, in einde A en op dag 90.",
         [c(162, 0), c(162, 1), c(162, 2), c(162, 3)]),
        ("Op het land", "Wie werkt, eet mee.", [c(165, 0), c(165, 1)]),
    ]),
    ("Andere dieren", [
        ("De grijze hond", "Zonder naam, eerst bang, daarna voorzichtig.",
         [c(112, 2), c(112, 3)]),
        ("De geiten", "Water en hooi, en graag je knopen.", [c(112, 0), c(112, 1)]),
        ("Bo, Pip, konijnen en de kat", "De rest van Vale's stal.", [p(31, 24, 36, 96, 96)]),
    ]),
    ("Boten en voertuigen", [
        ("TUESDAY", "De roeiboot, gerepareerd, met Mitchell aan de riemen en Murphy voorin.",
         [c(46, 0)]),
        ("De motorboot", "Half gezonken, niemand aan het roer.", [c(46, 1)]),
        ("De veerboot", "Ligt aan de ketting.", [p(18, 98, 54, 150, 106)]),
        ("De tankwagen", "Een van de laatste met drinkwater.", [p(14, 116, 76, 160, 118)]),
        ("De politiewagen", "Zonder brandstof midden op de weg.", [p(10, 3, 126, 48, 156)]),
        ("De ambulance", "Reed tot het niet meer kon.", [p(24, 44, 70, 98, 126)]),
        ("De goederenwagon", "Met de krijtboodschap.", [p(26, 0, 44, 64, 120)]),
        ("De blauwe auto", "Gestrand op de weg door het dal.", [p(34, 46, 88, 98, 118)]),
        ("Vale's fiets", "Met hard opgepompte banden.", [p(28, 83, 96, 108, 112)]),
    ]),
]
