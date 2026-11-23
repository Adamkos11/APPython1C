# Soubor: kavarna_uctenka.py
# Program načte objednávku, spočítá DPH, rozpočítá útratu a vytiskne účtenku.

SAZBA_DPH = 0.12          # 12% sazba DPH jako pojmenovaná konstanta
CISLO_OBJEDNAVKY = 247    # Pořadové číslo objednávky

print("=== POKLADNA ŠKOLNÍ KAVÁRNY ===")
zakaznik = input("Zadejte jméno objednávajícího: ").strip().capitalize()
napoj = input("Zadejte název nápoje: ").strip()
cena_kus = float(input("Zadejte cenu za 1 kus (s DPH v Kč): "))
pocet_kusu = int(input("Zadejte počet kusů: "))
pocet_osob = int(input("Mezi kolik přátel se útrata dělí? "))

# Výpočty
celkem_s_dph = cena_kus * pocet_kusu
celkem_bez_dph = celkem_s_dph / (1 + SAZBA_DPH)
castka_dph = celkem_s_dph - celkem_bez_dph
podil_na_osobu = celkem_s_dph / pocet_osob

# Tisk zarovnané účtenky pomocí f-stringů
cara = "=" * 42
hlavicka = f"ÚČTENKA #{CISLO_OBJEDNAVKY:04X}"
polozka_text = f"{napoj} ({pocet_kusu}x)"

print("\n" + cara)
print(f"{hlavicka:^42}")
print(cara)
print(f"{'Zákazník:':<22}{zakaznik:>20}")
print(f"{'Položka:':<22}{polozka_text:>20}")
print("-" * 42)
print(f"{'Základ bez DPH:':<22}{celkem_bez_dph:>17.2f} Kč")
print(f"{'DPH (12 %):':<22}{castka_dph:>17.2f} Kč")
print(f"{'CELKEM K ÚHRADĚ:':<22}{celkem_s_dph:>17.2f} Kč")
print("-" * 42)
print(f"{'Podíl na 1 osobu:':<22}{podil_na_osobu:>17.2f} Kč")
print(cara)
print(f"Ladicí výpis: {pocet_kusu=}, {pocet_osob=}")