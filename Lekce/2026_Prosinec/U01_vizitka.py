jmeno = input("Zadejte jméno: ").strip()
prijmeni = input("Zadejte příjmení: ").strip()
trida = input("Zadejte třídu: ").strip()

cele_jmeno_velke = f"{prijmeni} {jmeno}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"

email = f"{login}@school.com"
pocet_pismen = len(jmeno) + len(prijmeni)
cara = "-" * 40
print("\n" + cara)
print(f"{'ŠKOLNÍ VIZITKA':^40}")
print(cara)
print(f"{'Jméno a příjmení:':<20}{cele_jmeno_velke:}")
print(f"{'Třída:':<20}{trida:}")
print(f"{'Školní login:':<20}{login:}")
print(f"{'Školní email:':<20}{email:}")
print(f"{'Počet písmen:':<20}{pocet_pismen:}")
print(cara)
