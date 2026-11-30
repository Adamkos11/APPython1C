# Vizitka
jmeno = input("Zadejte jméno: ").strip()
prijmeni = input("Zadejte příjmení: ").strip()
trida = input("Zadejte třídu: ").strip().upper()

# Tisk vizitky
cele_jmeno_velke = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@school.com"
pocet_pismen = len(jmeno) + len(prijmeni)



print(cele_jmeno_velke)
print(login)
print(pocet_pismen)
print(email)

