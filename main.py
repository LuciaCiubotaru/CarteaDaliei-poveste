"""
main.py — programul pe care îl pornește utilizatorul.
Responsabil: Membrul 3 (Interfață & Salvare)

Ce face:
  1. arată meniul și validează alegerile utilizatorului
  2. cere generatorului o poveste
  3. salvează povestea într-un fișier și o poate citi înapoi

Rulează programul:      python main.py
Rulează verificarea:    python main.py test

CE AI DE FĂCUT: caută „TODO” și completează.
"""

import os
import sys

from chestionar import TIPURI_POVESTE
from generator import genereaza_poveste, numara_cuvinte

FISIER_POVESTI = "povesti.txt"


# ---------------------------------------------------------------------
# 1. Validarea alegerilor
# ---------------------------------------------------------------------

def alege_tip():
    """
    Arată tipurile de poveste și cere un număr până primește unul valid.
    Exemplu complet — uită-te cum funcționează bucla while!
    """
    tipuri = list(TIPURI_POVESTE)
    print("\nCe fel de poveste vrei?")
    for numar, tip in enumerate(tipuri, start=1):
        print(f"  {numar}. {tip}")

    alegere = input("Scrie numărul: ").strip()
    while not (alegere.isdigit() and 1 <= int(alegere) <= len(tipuri)):
        alegere = input(f"Te rog scrie un număr între 1 și {len(tipuri)}: ").strip()

    return tipuri[int(alegere) - 1]


def cere_nume():
    """
    Cere numele eroului.
    Reguli: poate fi gol (generatorul alege atunci un nume),
            dar nu poate avea mai mult de 20 de caractere.
    """
    nume = input("Cum se numește eroul? (Enter = la întâmplare) ").strip()
<<<<<<< HEAD
    while len(nume) > 20:
        nume = input("Numele este prea lung (maxim 20 de caractere). Încearcă din nou: ").strip()
=======
    nume = input("Cum se numește eroul? (Enter = la întâmplare) ").strip()
    while len(nume) > 20:
        print("Numele este prea lung (maxim 20 de caractere).")
        nume = input("Te rog introdu un nume mai scurt (sau Enter = la întâmplare): ").strip()
    return nume
>>>>>>> main
    return nume


# ---------------------------------------------------------------------
# 2. Afișarea
# ---------------------------------------------------------------------

def afiseaza(titlu, text):
    print("\n" + "=" * 50)
    print(titlu.upper())
    print("=" * 50)
    print(text)
    print(f"\n({numara_cuvinte(text)} cuvinte)")


# ---------------------------------------------------------------------
# 3. Salvarea și citirea
# ---------------------------------------------------------------------

def salveaza_poveste(titlu, text, fisier=FISIER_POVESTI):
    """
    Adaugă povestea la sfârșitul fișierului (nu șterge ce era înainte).
    Indiciu:
        with open(fisier, "a", encoding="utf-8") as f:
            f.write(...)
    Scrie titlul, apoi textul, apoi un rând gol între povești.
    """
    with open(fisier, "a", encoding="utf-8") as f:
        f.write(f"{titlu}\n{text}\n\n")
    print("(salvarea nu e gata încă)")


def citeste_povesti(fisier=FISIER_POVESTI):
    """
    Citește și afișează toate poveștile salvate.
    Dacă fișierul nu există încă, afișează „Încă nu ai salvat nicio poveste.”
    Indiciu: verifică cu os.path.exists(fisier) sau folosește try/except FileNotFoundError.
    """
    if not os.path.exists(fisier):
        print("Încă nu ai salvat nicio poveste.")
        return

<<<<<<< HEAD
    with open(fisier, encoding="utf-8") as f:
        continut = f.read().strip()

    if not continut:
        print("Încă nu ai salvat nicio poveste.")
        return

    print("\n" + "=" * 50)
    print("POVEȘTI SALVATE")
    print("=" * 50)
    print(continut)
=======
    with open(fisier, "r", encoding="utf-8") as f:
        continut = f.read()

    if not continut.strip():
        print("Încă nu ai salvat nicio poveste.")
    else:
        print("\n" + "=" * 50)
        print(continut)
    print("(citirea nu e gata încă)")
>>>>>>> main


# ---------------------------------------------------------------------
# 4. Meniul
# ---------------------------------------------------------------------

def meniu():
    print("✨ Bine ai venit la GENERATORUL DE POVEȘTI! ✨")
    while True:
        print("\n1. Poveste nouă")
        print("2. Vezi poveștile salvate")
        print("3. Ieșire")
        optiune = input("Ce alegi? ").strip()

        if optiune == "1":
            tip = alege_tip()
            nume = cere_nume()
            titlu, text = genereaza_poveste(tip, nume)
            afiseaza(titlu, text)
<<<<<<< HEAD
            raspuns = input("\nSalvezi povestea? (da/nu) ").strip().lower()
=======
            raspuns = input("Salvezi povestea? (da/nu) ").strip().lower()
>>>>>>> main
            if raspuns == "da":
                salveaza_poveste(titlu, text)
        elif optiune == "2":
            citeste_povesti()
        elif optiune == "3":
            print("La revedere! 📚")
            break
        else:
            print("Alege 1, 2 sau 3.")


# ======================================================================
# Verificare automată — NU trebuie modificată.
# Rulează:  python main.py test
# ======================================================================
def verificare():
    fisier_test = "test_povesti.txt"
    if os.path.exists(fisier_test):
        os.remove(fisier_test)

    probleme_gasite = []
    salveaza_poveste("Titlu unu", "Text unu", fisier_test)
    salveaza_poveste("Titlu doi", "Text doi", fisier_test)

    if not os.path.exists(fisier_test):
        probleme_gasite.append("salveaza_poveste nu creează fișierul")
    else:
        with open(fisier_test, encoding="utf-8") as f:
            continut = f.read()
        if "Titlu unu" not in continut or "Text unu" not in continut:
            probleme_gasite.append("salveaza_poveste nu scrie titlul și textul")
        if "Titlu doi" not in continut or "Titlu unu" not in continut:
            probleme_gasite.append("a doua poveste o șterge pe prima (folosește modul \"a\")")
        os.remove(fisier_test)

    try:
        print("Test citire fișier inexistent:", end=" ")
        citeste_povesti("fisier_care_nu_exista.txt")
    except FileNotFoundError:
        probleme_gasite.append("citeste_povesti se strică dacă fișierul nu există")

    print()
    if probleme_gasite:
        print("Mai ai de lucru:")
        for p in probleme_gasite:
            print("   ⏳", p)
        print("\nCaută „TODO” în fișier. (Validarea numelui și întrebarea de salvare le testezi manual.)")
    else:
        print("🎉 Salvarea și citirea funcționează! Testează și manual: python main.py")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        verificare()
    else:
<<<<<<< HEAD
        meniu()
=======
        meniu()
>>>>>>> main
