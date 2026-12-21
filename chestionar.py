TIPURI_POVESTE = {
    # ------------------------------------------------------------------
    # AVENTURĂ — exemplu aproape complet. Uită-te aici cum se scrie!
    # ------------------------------------------------------------------
    "aventura": {
        "personaje": [
            "un pirat curajos",
            "o exploratoare tânără",
            "un cavaler stângaci",
            "print ingamfat",
            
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
            "sa devina regele al regatului",
        ],
        "probleme": [
            "o furtună mareata",
            "un pod prăbușit",
            "un dragon furios",
            "o capcană ascunsă",
        ],
        "finaluri": [
            "s-a întors acasă ca un adevărat erou",
            "a găsit comoara, dar a împărțit-o cu tot satul",
            "acesta nu a reusit si a fost inchis in temnita",
        ],
    },

    # ------------------------------------------------------------------
    # SF — început, mai trebuie completat
    # ------------------------------------------------------------------
    "sf": {
        "personaje": [
            "un astronaut curios",
            "o hackeriță genială",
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
        ],
        "probleme": [
            "o ploaie de meteoriți",
            "un virus informatic",
            "inamici extrateresti",
            "sabotatori din statia Mega",
        ],
        "finaluri": [
            "a salvat galaxia",
            "au pierdut impotriva inamicilor",
            "au salvat planeta Blaap"

        ],
    },

    # ------------------------------------------------------------------
    # COMEDIE — aproape gol, e rândul tău! 😄
    # ------------------------------------------------------------------
    "comedie": {
        "personaje": [
            "un pisoi leneș",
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
