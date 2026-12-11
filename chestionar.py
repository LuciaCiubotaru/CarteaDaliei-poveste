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
    # ------------------------------------------------------------------
    "aventura": {
        "personaje": [
            "un pirat curajos",
            "o exploratoare tânără",
            "un cavaler stângaci",
            "un băiat pe nume Crăciun"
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
            "să devină precum bunicul său"
        ],
        "probleme": [
            "o furtună uriașă",
            "un pod prăbușit",
            "un dragon furios",
            "o capcană ascunsă",
            "dar nu avea forța sau carimsa bunicului său"
        ],
        "finaluri": [
            "s-a întors acasă ca un adevărat erou",
            "a găsit comoara, dar a împărțit-o cu tot satul",
            "a devenit un adevărat Crăciun, nu numai el, ci și ziua de 25 decembrie"
        ],
    },

    # ------------------------------------------------------------------
    # SF
    # ------------------------------------------------------------------
    "sf": {
        "personaje": [
            "un astronaut curios",
            "o hackeriță genială",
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
        ],
        "probleme": [
            "o ploaie de meteoriți",
            "un virus informatic",
            "oamenii rezistă",
            "cristalul se sparge",
            "nava îi explodează"
        ],
        "finaluri": [
            "a salvat galaxia",
            "cristalul este readus acasă",
            "astronautul moare, trupul lui fiind adus acaasă",
            "liderul omorât, iar portalul nu a fost lăsat a se forma"
        ],
    },

    # ------------------------------------------------------------------
    # COMEDIE
    # ------------------------------------------------------------------
    "comedie": {
        "personaje": [
            "un pisoi leneș",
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
        ],
    },

    # ------------------------------------------------------------------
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