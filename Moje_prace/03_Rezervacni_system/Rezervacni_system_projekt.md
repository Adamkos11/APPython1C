# Rezervační systém kina

## Spuštění

- Webová aplikace je v souboru `Rezervacni_System_Aplikace.html`.
- Otevři HTML soubor v internetovém prohlížeči.
- Rezervace a nastavení se ukládají do `localStorage` daného prohlížeče.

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
