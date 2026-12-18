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
    # AVENTURĂ — exemplu aproape complet. Uită-te aici cum se scrie!
    # ------------------------------------------------------------------
    "aventura": {
        "personaje": [
            "un pirat curajos",
            "o exploratoare tânără",
            "un cavaler stângaci",
            "o maimuta vorbitoare",
            # TODO: adaugă încă un personaj de aventură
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
            "pe plaja secreta din hawaii",
            # TODO: adaugă încă un obiectiv
        ],
        "probleme": [
            "o furtună uriașă",
            "un pod prăbușit",
            "un dragon furios",
            "o capcană ascunsă",
            "o sirena malefica",
        ],
        "finaluri": [
            "s-a întors acasă ca un adevărat erou",
            "a găsit comoara, dar a împărțit-o cu tot satul",
            "i-a mancat cainele rasplata primita cand a invins raul",
            # TODO: adaugă un final surprinzător
        ],
    },

    # ------------------------------------------------------------------
    # SF — început, mai trebuie completat
    # ------------------------------------------------------------------
    "sf": {
        "personaje": [
            "un astronaut curios",
            "o hackeriță genială",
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
        ],
        "probleme": [
            "o ploaie de meteoriți",
            "un virus informatic",
            "o ploaie de pirania",
            "un soim care vrea sa ii ia harta",
            # TODO: încă 2 probleme SF
        ],
        "finaluri": [
            "a salvat galaxia",
            "a fost aplaudat de toti satenii",
            "a primit o statuie cu fata lui",
            # TODO: încă 2 finaluri SF
        ],
    },

    # ------------------------------------------------------------------
    # COMEDIE — aproape gol, e rândul tău! 😄
    # ------------------------------------------------------------------
    "comedie": {
        "personaje": [
            "un pisoi leneș",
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
        ],
    },

    # ------------------------------------------------------------------
    # BONUS: inventează un tip nou de poveste (basm, mister, horror ușor...)
    # Copiază structura de mai sus și completează toate cele 5 liste.
    # ------------------------------------------------------------------
}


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
        print("Mai ai de completat. Caută „TODO” în fișier.")
