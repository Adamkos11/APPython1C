# Rezervační systém kina

## Spuštění

- Webová aplikace je v souboru `Rezervacni_System_Aplikace.html`.
- Otevři HTML soubor v internetovém prohlížeči.
- Rezervace a nastavení se ukládají do `localStorage` daného prohlížeče.
- Tlačítka **Exportovat JSON** a **Importovat JSON** přenášejí data mezi
  prohlížečem a Pythonem. Exportovaný soubor pojmenuj
  `Rezervacni_system.json` a ulož ho vedle `Rezervacni_system.py`.
- Spusť `python Rezervacni_system.py` a zadej ID promítání a sedadlo. Python
  uloží rezervaci do stejného JSON souboru. V prohlížeči pak importuj tento
  soubor, aby se změna projevila i na webu.

## Osobní cíl

Cílem je lépe pochopit spojení práce s daty, uživatelskou logikou a ukládáním
stavu aplikace. HTML a Python nyní používají stejný formát JSON souboru; přenos
mezi prohlížečem a Pythonem se provádí exportem a importem souboru.

## Funkce webové aplikace

- Zákazník vybere nadcházející promítání, zvolí sedadla a vytvoří rezervaci.
- Promítání po plánovaném začátku zmizí z nabídky; otevřená stránka nabídku
  aktualizuje automaticky.
- U vybraného filmu se zobrazí podrobnosti a cena, pokud jsou nastavené.
- Správce se přihlásí kódem `2468` a může zvolit jednu ze tří částí:
  - **Upravit kino** – název, informace a velikost sálu.
  - **Promítání a sedadla** – úprava názvu, data, času, podrobností a ceny;
    správa rezervací sedadel a smazání promítání.
  - **Přidat filmy** – přidání více promítání najednou. Každé má název,
    datum, čas, podrobnosti a cenu. Tlačítko **Přidat další film** přidá
    do dávky další formulář.
- Nová promítání přebírají velikost sálu z nastavení kina. Neplatná dávka se
  neuloží.
