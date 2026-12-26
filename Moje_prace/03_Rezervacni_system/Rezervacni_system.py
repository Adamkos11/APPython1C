import getpass
import json
from pathlib import Path

SOUBOR = Path(__file__).with_name("Rezervacni_system.json")
KOD_SPRAVCE = "2468"


def nacti_data():
    """Načte uložený stav rezervací ze souboru vedle tohoto programu."""
    with SOUBOR.open(encoding="utf-8") as soubor:
        return json.load(soubor)


def uloz_data(data):
    """Zapíše stav rezervací tak, aby se české znaky správně zobrazily."""
    with SOUBOR.open("w", encoding="utf-8") as soubor:
        json.dump(data, soubor, ensure_ascii=False, indent=2)


def rezervuj_misto(data, id_filmu, radek, sloupec):
    # Převedení uživatelských čísel řady a sedadla na indexy od nuly zabraňuje
    # chybnému zápisu mimo pole sedadel i překryvu už obsazeného sedadla.
    film = next((f for f in data["filmy"] if f["id"] == id_filmu), None)
    if film is None:
        raise ValueError("Film nebyl nalezen.")

    sedadla = film["sedadla"]
    radek -= 1
    sloupec -= 1

    if not (0 <= radek < len(sedadla) and 0 <= sloupec < len(sedadla[radek])):
        raise ValueError("Takové sedadlo neexistuje.")
    if sedadla[radek][sloupec] == 1:
        raise ValueError("Sedadlo už je obsazené.")

    sedadla[radek][sloupec] = 1
    uloz_data(data)


def prihlas_spravce():
    kod = getpass.getpass("Zadej kód správce: ")
    return kod == KOD_SPRAVCE