import getpass
import json
from pathlib import Path

SOUBOR = Path(__file__).with_name("Rezervacni_system.json")
KOD_SPRAVCE = "2468"


def nacti_data():
    """Načte společný JSON soubor používaný také webovou aplikací."""
    with SOUBOR.open(encoding="utf-8") as soubor:
        data = json.load(soubor)

    if not isinstance(data, dict) or not isinstance(data.get("promitani"), list):
        raise ValueError("JSON soubor neobsahuje seznam 'promitani'.")
    return data


def uloz_data(data):
    """Zapíše společný stav webové aplikace v UTF-8 formátu JSON."""
    with SOUBOR.open("w", encoding="utf-8") as soubor:
        json.dump(data, soubor, ensure_ascii=False, indent=2)


def rezervuj_misto(data, id_filmu, radek, sloupec):
    # Převedení uživatelských čísel řady a sedadla na indexy od nuly zabraňuje
    # chybnému zápisu mimo pole sedadel i překryvu už obsazeného sedadla.
    promitani = next(
        (item for item in data["promitani"] if item["id"] == id_filmu),
        None
    )
    if promitani is None:
        raise ValueError("Promítání nebylo nalezeno.")

    sedadla = promitani["sedadla"]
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


def main():
    """Provede jednu rezervaci v datech exportovaných z webové aplikace."""
    data = nacti_data()
    if not data["promitani"]:
        print("V souboru nejsou žádná promítání.")
        return

    print("Dostupná promítání:")
    for promitani in data["promitani"]:
        print(
            f"{promitani['id']}: {promitani['nazev']} "
            f"({promitani['datum']} {promitani['cas']})"
        )

    try:
        id_promitani = int(input("Zadej ID promítání: "))
        radek = int(input("Zadej číslo řady: "))
        sloupec = int(input("Zadej číslo sedadla: "))
        rezervuj_misto(data, id_promitani, radek, sloupec)
    except ValueError as chyba:
        print(f"Rezervaci se nepodařilo provést: {chyba}")
        return

    print("Sedadlo bylo rezervováno. Importuj aktualizovaný JSON zpět do webové aplikace.")


if __name__ == "__main__":
    main()
