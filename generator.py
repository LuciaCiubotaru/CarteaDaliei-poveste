"""
generator.py — „motorul” care construiește povestea.
Responsabil: Membrul 2 (Logic / Engine)

Ia datele din chestionar.py, alege la întâmplare câte un element din
fiecare listă și le pune într-o poveste.
Fișierul NU folosește input() și NU salvează nimic — asta face main.py.

CONTRACTUL CU main.py (nu-l schimba fără să anunți echipa):
    genereaza_poveste(tip, nume_erou)  ->  (titlu, text)

CE AI DE FĂCUT: caută „TODO” și completează.
Rulează  python generator.py  ca să vezi ce mai lipsește.
"""

import random

from chestionar import TIPURI_POVESTE


def alege(lista):
    """
    Alege un element la întâmplare dintr-o listă.
    Dacă lista e goală (Membrul 1 încă n-a completat-o), întoarce „???”
    ca programul să nu se strice.
    """
    if len(lista) == 0:
        return "???"
    return random.choice(lista)


def alege_elemente(tip):
    """
    Pentru tipul de poveste dat, alege câte un element din fiecare listă.
    Întoarce un dicționar, de exemplu:
        {"personaj": "un pirat curajos", "loc": "pe o insulă misterioasă", ...}
    """
    date = TIPURI_POVESTE[tip]
    elemente = {
        "personaj": alege(date["personaje"]),
        "loc": alege(date["locuri"]),
        "obiectiv": alege(date["obiective"]),
        "problema": alege(date["probleme"]),
        "final": alege(date["finaluri"]),
    }
    return elemente


def genereaza_poveste(tip, nume_erou):
    """
    Construiește povestea. Întoarce (titlu, text).
    - tip: un tip din chestionar.py, ex. "aventura"
    - nume_erou: numele scris de utilizator
    """
    if tip not in TIPURI_POVESTE:
        raise ValueError(f"Tip necunoscut: {tip}")

    if not nume_erou or not nume_erou.strip():
        nume_erou = random.choice(["Ana", "Matei", "Ioana", "Luca"])
    e = alege_elemente(tip)

    text = (
        f"A fost odată {e['personaj']} pe nume {nume_erou}, care trăia {e['loc']}. "
        f"A fost odată {e['personaj']} pe nume {nume_erou}, care trăia {e['loc']}. "
        f"{nume_erou} voia {e['obiectiv']}, dar a apărut o problemă: {e['problema']}. "
        f"În cele din urmă, totul s-a încheiat așa: {e['final']}."
    )

    titluri_posibile = [
        f"Povestea lui {nume_erou}",
        f"Marea aventură a lui {nume_erou}",
        f"Secretul din {e['loc']} — {nume_erou}",
    ]
    titlu = random.choice(titluri_posibile)

    return titlu, text


def numara_cuvinte(text):
    """Întoarce câte cuvinte are textul. Indiciu: text.split()"""
    return len(text.split())


# ======================================================================
# Verificare automată — NU trebuie modificată.
# Rulează:  python generator.py
# ======================================================================
if __name__ == "__main__":
    probleme_gasite = []

    tip_test = next(iter(TIPURI_POVESTE))
    elemente = alege_elemente(tip_test)
    for cheie in ["personaj", "loc", "obiectiv", "problema", "final"]:
        if cheie not in elemente:
            probleme_gasite.append(f"alege_elemente nu întoarce '{cheie}'")

    titlu, text = genereaza_poveste(tip_test, "Zuzu")
    print("📖 Poveste de test:\n")
    print(titlu.upper())
    print(text, "\n")

    if "Zuzu" not in text:
        probleme_gasite.append("numele eroului nu apare în poveste")
    date_test = TIPURI_POVESTE[tip_test]
    for cheie, lista in [("obiectiv", "obiective"), ("problema", "probleme"), ("final", "finaluri")]:
        if date_test[lista] and not any(element in text for element in date_test[lista]):
            probleme_gasite.append(f"'{cheie}' nu apare în poveste")

    _, text_fara_nume = genereaza_poveste(tip_test, "")
    if "pe nume ," in text_fara_nume or "pe nume  " in text_fara_nume:
        probleme_gasite.append("când numele e gol, nu se alege un nume la întâmplare")

    try:
        genereaza_poveste("tip-care-nu-exista", "Zuzu")
        probleme_gasite.append("un tip greșit nu dă ValueError")
    except ValueError:
        pass
    except KeyError:
        probleme_gasite.append("un tip greșit dă KeyError în loc de ValueError cu mesaj clar")

    if numara_cuvinte("A fost odată") != 3:
        probleme_gasite.append("numara_cuvinte nu numără corect")

    if probleme_gasite:
        print("Mai ai de lucru:")
        for p in probleme_gasite:
            print("   ⏳", p)
        print("\nCaută „TODO” în fișier.")
    else:
        print("🎉 Totul funcționează! Poți face pull request.")