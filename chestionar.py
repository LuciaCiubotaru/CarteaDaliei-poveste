<<<<<<< HEAD
"""
chestionar.py — „baza de date” a poveștilor.
Responsabil: Membrul 1 (Content & Data)

Aici stau toate „ingredientele” poveștii: personaje, locuri, obiective,
probleme și finaluri, grupate pe tipuri de poveste.
Fișierul NU are logică (fără if, for, input) — doar liste cu texte.

⚠️ Nu schimba numele cheilor ("personaje", "locuri", ...) fără să anunți
   echipa: generatorul (Membrul 2) le folosește exact așa.

REGULI DE SCRIERE (ca textele să sune bine în propoziție):
  personaje -> cu articol:            "un pirat curajos"
  locuri    -> cu prepoziție:         "pe o insulă misterioasă"
  obiective -> încep cu „să” + verb:  "să găsească o comoară"
  probleme  -> cu articol:            "o furtună uriașă"
  finaluri  -> verb la trecut:        "a devenit legendă"

TESTUL PROPOZIȚIEI — citește cu voce tare:
  "A fost odată [personaj] care trăia [loc] și voia [obiectiv].
   Dar a apărut [problemă]. În final, eroul [final]."

CE AI DE FĂCUT: caută „TODO” și completează. Fiecare listă trebuie să aibă
cel puțin 4 elemente (finalurile cel puțin 3).
Rulează  python chestionar.py  ca să vezi ce mai lipsește.
"""

TIPURI_POVESTE = {
    # ------------------------------------------------------------------
    # AVENTURĂ
=======
TIPURI_POVESTE = {
    # ------------------------------------------------------------------
    # AVENTURĂ — exemplu aproape complet. Uită-te aici cum se scrie!
>>>>>>> main
    # ------------------------------------------------------------------
    "aventura": {
        "personaje": [
            "un pirat curajos",
            "o exploratoare tânără",
            "un cavaler stângaci",
<<<<<<< HEAD
            "o maimuta vorbitoare",
            # TODO: adaugă încă un personaj de aventură
=======
<<<<<<< HEAD
            "un băiat pe nume Crăciun"
=======
            "print ingamfat",
            
>>>>>>> main
>>>>>>> main
        ],
        "locuri": [
            "pe o insulă misterioasă",
            "în munții Carpați",
            "într-o junglă uriașă",
            "pe fundul oceanului",
        ],
        "obiective": [
            "să găsească o comoară pierdută",
            "să salveze satul de un blestem",
            "să ajungă primul pe vârful muntelui",
<<<<<<< HEAD
            "pe plaja secreta din hawaii",
            # TODO: adaugă încă un obiectiv
=======
<<<<<<< HEAD
            "să devină precum bunicul său"
=======
            "sa devina regele al regatului",
>>>>>>> main
>>>>>>> main
        ],
        "probleme": [
            "o furtună uriașă",
            "un pod prăbușit",
            "un dragon furios",
            "o capcană ascunsă",
<<<<<<< HEAD
            "o sirena malefica",
=======
<<<<<<< HEAD
            "dar nu avea forța sau carimsa bunicului său"
=======
>>>>>>> main
>>>>>>> main
        ],
        "finaluri": [
            "s-a întors acasă ca un adevărat erou",
            "a găsit comoara, dar a împărțit-o cu tot satul",
<<<<<<< HEAD
            "i-a mancat cainele rasplata primita cand a invins raul",
            # TODO: adaugă un final surprinzător
=======
<<<<<<< HEAD
            "a devenit un adevărat Crăciun, nu numai el, ci și ziua de 25 decembrie"
=======
            "acesta nu a reusit si a fost inchis in temnita",
>>>>>>> main
>>>>>>> main
        ],
    },

    # ------------------------------------------------------------------
<<<<<<< HEAD
    # SF
=======
    # SF — început, mai trebuie completat
>>>>>>> main
    # ------------------------------------------------------------------
    "sf": {
        "personaje": [
            "un astronaut curios",
            "o hackeriță genială",
<<<<<<< HEAD
            "o pisica vorbitoare",
            "un vanzator suspicios",
            # TODO: încă 2 personaje SF (ex: un robot, un extraterestru...)
        ],
        "locuri": [
            "pe o stație spațială",
            "in cascada secretelor",
            "in padurea zanelor",
            "intr-un calculator gigantic",
            # TODO: încă 3 locuri SF (planete, nave, orașe din viitor...)
        ],
        "obiective": [
            "să repare mașina timpului",
            "sa invinga raufacatorul",
            "sa faca rost de cheia usii magice",
            "sa gaseasca cela 3 pietre pretiose ale taramului",
            # TODO: încă 3 obiective SF
=======
<<<<<<< HEAD
            "un om care s-a plictisit",
            "un Vortegaunt pierdut"
        ],
        "locuri": [
            "pe o stație spațială",
            "pe lumea dintre lumi, Xen",
            "în abisul infinit numit spațiu",
            "pe o planetă dominată de o putere intergalactică"
        ],
        "obiective": [
            "să repare mașina timpului",
            "să detroneze liderul și să înceteze formarea unui portal spre lumea extratereștilor",
            "să preia cristalul de la omanii în control",
            "să ajungă acasă"
=======
            "Macroflump-9",
            "Bleebop",
        ],
        "locuri": [
            "pe o stație spațială",
            "planeta Blaap",
            "Statia Mega",
            "Marte",
        ],
        "obiective": [
            "să repare mașina timpului",
            "sa salveze planeta Blaap",
            "sa repare statia Mega",
            "sa viziteze planeta Marte",
>>>>>>> main
>>>>>>> main
        ],
        "probleme": [
            "o ploaie de meteoriți",
            "un virus informatic",
<<<<<<< HEAD
            "o ploaie de pirania",
            "un soim care vrea sa ii ia harta",
            # TODO: încă 2 probleme SF
        ],
        "finaluri": [
            "a salvat galaxia",
            "a fost aplaudat de toti satenii",
            "a primit o statuie cu fata lui",
            # TODO: încă 2 finaluri SF
=======
<<<<<<< HEAD
            "oamenii rezistă",
            "cristalul se sparge",
            "nava îi explodează"
        ],
        "finaluri": [
            "a salvat galaxia",
            "cristalul este readus acasă",
            "astronautul moare, trupul lui fiind adus acaasă",
            "liderul omorât, iar portalul nu a fost lăsat a se forma"
=======
            "inamici extrateresti",
            "sabotatori din statia Mega",
        ],
        "finaluri": [
            "a salvat galaxia",
            "au pierdut impotriva inamicilor",
            "au salvat planeta Blaap"

>>>>>>> main
>>>>>>> main
        ],
    },

    # ------------------------------------------------------------------
<<<<<<< HEAD
    # COMEDIE
=======
    # COMEDIE — aproape gol, e rândul tău! 😄
>>>>>>> main
    # ------------------------------------------------------------------
    "comedie": {
        "personaje": [
            "un pisoi leneș",
<<<<<<< HEAD
            "un caine care ochii mult prea mari",
            "o pasare care are o palarie vorbitoare",
            "o buburuza care spune glume din 5 in 5 minute",
            # TODO: încă 3 personaje amuzante
        ],
        "locuri": [
            "in beciul scolii",
            "in podul castelului abandonat",
            "in camera secreta a raufacatorului",
            "in camara mamei sale",
            # TODO: 4 locuri (ex: "într-o cantină școlară")
        ],
        "obiective": [
            "sa castige un million de lei",
            "sa gaseasca un spiridus care se joaca uno",
            "sa prinda dinozaurul cel mic",
            "sa gateasca cea mai buna pizza",
            # TODO: 4 obiective amuzante (ex: "să mănânce cel mai mare tort din lume")
        ],
        "probleme": [
            "un taur ii ia sabia",
            "cainele ii ia mancarea",
            "si-a sclintit spranceana",
            "ii este foame",            
            # TODO: 4 probleme amuzante (ex: "o invazie de găini")
        ],
        "finaluri": [
            "cade cu tortul pe jos",
            "a primit un e-mail rautacios de la raufacator",
            "spune o gluma buna si toata lumea rade",
            # TODO: 3 finaluri amuzante
=======
<<<<<<< HEAD
            "o oaie de pluș",
            "un clovn",
            "gemeni poznași"
        ],
        "locuri": [
            "în curtea bunicii",
            "pe biroul prietenului cel mai bun",
            "la circ",
            "la școală, în ora de mate"
        ],
        "obiective": [
            "să prindă un șoarece",
            "să pătreacă tot timpul cu al ei stăpân",
            "să-i distreze pe copii",
            "să o enerveze pe doamna profesoară"
        ],
        "probleme": [
            "vin găini și o iau nîn valuri spre casă",
            "dar vine fratele stăpânului și este zguduită",
            "jonglează, dar pică și dă peste baloane",
            "un avion de-al lor a nimerit-o pe doamna"
        ],
        "finaluri": [
            "pisica ajunge acasă cu un teanc de șoricei drept masă",
            "fratele este fericit de noua sa jucărie",
            "baloanelese agață de el și îl duc la cer",
            "primesc o observație și nota scăzută la purtare"
=======
            "un soarece nazdravan",
            "un caine cu multa energie",
            "un hamster inteligent"
        ],
        "locuri": [
            "casa stapanului",
            "curtea casei",
            "strada rasului",
            "orasul Laughoville",
            
        ],
        "obiective": [
            "sa doarma la nesfarsit",
            "sa ajunga pe luna",
            "sa se joace cu cel mai bun os din lume",
            "sa devina un inventator",

        ],
        "probleme": [
            "un gangul de motani rai",
            "oameni din oras care ii pot prinde",
            "papaglul malefic care vrea sa le faca rau",
            "invazie de gaini care au fost lasati accidental",
        ],
        "finaluri": [
            "cei patru ajung pe luna si locuiesc acolo",
            "Oameni iau pus intrun centru de adoptie",
            "Papagalul ia oprit pe cei patru si a cucerit lumea"
>>>>>>> main
>>>>>>> main
        ],
    },

    # ------------------------------------------------------------------
<<<<<<< HEAD
    # MISTER
    # ------------------------------------------------------------------

    "mister": {
            "personaje": [
            "un detectiv amator",
            "o jurnalistă de investigație",
            "un bibliotecar nocturn",
            "un paznic de far",
        ],
        "locuri": [
            "într-un conac vechi",
            "într-o gară părăsită",
            "într-un muzeu închis noaptea",
            "într-un oraș învăluit în ceață",
        ],
        "obiective": [
            "să dezlege enigma tabloului dispărut",
            "să afle cine a trimis biletul anonim",
            "să deschidă seiful încuiat de un secol",
            "să descopere ce se ascunde în subsol",
        ],
        "probleme": [
            "o pană de curent bruscă",
            "o urmă falsă lăsată intenționat",
            "o ușă care s-a încuiat singură",
            "un mesaj cifrat greu de descifrat",
        ],
        "finaluri": [
            "a descoperit adevărul și a rezolvat cazul",
            "a găsit indiciul cheie chiar înainte de zori",
            "a scos la iveală un secret vechi de zeci de ani",
        ],
    },
}
=======
    # BONUS: inventează un tip nou de poveste (basm, mister, horror ușor...)
    # Copiază structura de mai sus și completează toate cele 5 liste.
    # ------------------------------------------------------------------
}


>>>>>>> main
# ======================================================================
# Verificare automată — NU trebuie modificată.
# Rulează:  python chestionar.py
# ======================================================================
if __name__ == "__main__":
    CHEI = ["personaje", "locuri", "obiective", "probleme", "finaluri"]
    MINIM = {"personaje": 4, "locuri": 4, "obiective": 4, "probleme": 4, "finaluri": 3}

    totul_ok = True
    for tip, date in TIPURI_POVESTE.items():
        print(f"\n📖 {tip.upper()}")
        for cheie in CHEI:
            if cheie not in date:
                print(f"   ❌ lipsește cheia '{cheie}'")
                totul_ok = False
                continue
            are = len(date[cheie])
            trebuie = MINIM[cheie]
            if are >= trebuie:
                print(f"   ✅ {cheie}: {are}")
            else:
                print(f"   ⏳ {cheie}: {are} (mai trebuie {trebuie - are})")
                totul_ok = False

    print()
    if totul_ok:
        print("🎉 Totul e complet! Poți face pull request.")
    else:
<<<<<<< HEAD
        print("Mai ai de completat. Caută „TODO” în fișier.")
=======
        print("Mai ai de completat. Caută „TODO” în fișier.")
>>>>>>> main
