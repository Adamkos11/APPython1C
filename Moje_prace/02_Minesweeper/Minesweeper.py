import random
import sys

import pygame


# Rozměry herní plochy jsou v pixelech; horní lišta je mimo mřížku.
VELIKOST_POLICKA = 32
VYSKA_LISTY = 44

# Každá úroveň určuje počet sloupců, řádků a min.
UROVNE = {
    "lehka": {"nazev": "LEHKA", "sirky": 9, "vysky": 9, "miny": 10},
    "stredni": {"nazev": "STREDNI", "sirky": 16, "vysky": 16, "miny": 40},
    "tezka": {"nazev": "TEZKA", "sirky": 30, "vysky": 16, "miny": 99},
}

SIRKA_MENU = 520
VYSKA_MENU = 280

BARVA_POZADI = (30, 30, 46)
BARVA_LISTY = (24, 24, 37)
BARVA_SKRYTO = (137, 180, 250)
BARVA_ODHALENO = (205, 214, 244)
BARVA_MRIZKA = (30, 30, 46)
BARVA_MINA = (243, 139, 168)
BARVA_VLAJKY = (250, 179, 135)
BARVA_TEXTU = (205, 214, 244)
BARVA_VITEZSTVI = (166, 227, 161)
BARVA_PROHRA = (243, 139, 168)

# Barvy čísel ukazují, kolik min sousedí s odhaleným políčkem.
BARVY_CISEL = {
    1: (35, 75, 180),
    2: (30, 115, 55),
    3: (190, 40, 50),
    4: (65, 50, 150),
    5: (140, 45, 50),
    6: (20, 115, 125),
    7: (45, 45, 55),
    8: (95, 105, 120),
}


class HraMinesweeper:
    """Spravuje stav hry, vstupy hráče a vykreslování okna."""

    def __init__(self) -> None:
        """Připraví Pygame a zobrazí nabídku obtížnosti."""
        pygame.init()
        pygame.display.set_caption("Minesweeper")

        self.okno = pygame.display.set_mode((SIRKA_MENU, VYSKA_MENU))
        self.hodiny = pygame.time.Clock()
        self.pismo = pygame.font.SysFont("Segoe UI", 20, bold=True)
        self.pismo_info = pygame.font.SysFont("Segoe UI", 18)
        self.pismo_menu = pygame.font.SysFont("Segoe UI", 24, bold=True)
        self.rezim = "menu"
        self.prechozi_vysledek = ""
        self.uroven = "stredni"
        self.nastav_uroven("stredni")
        self.rezim = "menu"

    def nastav_uroven(self, nazvy_klice: str) -> None:
        """Nastaví rozměry a počet min pro vybranou úroveň."""
        nastaveni = UROVNE[nazvy_klice]
        self.uroven = nazvy_klice
        self.SIRKA_POLI = nastaveni["sirky"]
        self.VYSKA_POLI = nastaveni["vysky"]
        self.POCET_MIN = nastaveni["miny"]
        self.SIRKA_OKNA = self.SIRKA_POLI * VELIKOST_POLICKA
        self.VYSKA_OKNA = VYSKA_LISTY + self.VYSKA_POLI * VELIKOST_POLICKA
        self.okno = pygame.display.set_mode((self.SIRKA_OKNA, self.VYSKA_OKNA))
        self.nova_hra()

    def zobraz_menu(self, vysledek: str = "") -> None:
        """Přepne z herní plochy do nabídky, případně zobrazí výsledek."""
        self.rezim = "menu"
        self.prechozi_vysledek = vysledek
        self.okno = pygame.display.set_mode((SIRKA_MENU, VYSKA_MENU))

    def nova_hra(self) -> None:
        """Vynuluje stav kola; rozmístění min se odloží až na první klik."""
        self.rezim = "hra"
        self.miny: set[tuple[int, int]] = set()
        self.odhalena: set[tuple[int, int]] = set()
        self.vlajky: set[tuple[int, int]] = set()
        self.konec_hry = False
        self.vitezstvi = False
        self.prvni_klik = True

    def sousede(self, radek: int, sloupec: int):
        """Postupně vrací platné sousední souřadnice včetně diagonál."""
        for delta_radek in (-1, 0, 1):
            for delta_sloupec in (-1, 0, 1):
                if delta_radek == 0 and delta_sloupec == 0:
                    continue

                soused_radek = radek + delta_radek
                soused_sloupec = sloupec + delta_sloupec
                if (
                    0 <= soused_radek < self.VYSKA_POLI
                    and 0 <= soused_sloupec < self.SIRKA_POLI
                ):
                    yield soused_radek, soused_sloupec

    def vytvor_miny(self, prvni_policko: tuple[int, int]) -> None:
        # První klik nesmí být náhodou mina ani okamžité zobrazení celé okolní
        # oblasti. Nejnebezpečnější stav se proto vytvoří až po prvním výběru.
        # První políčko i jeho okolí jsou bezpečné pro začátek hry.
        zakazane_policka = {prvni_policko}
        zakazane_policka.update(self.sousede(*prvni_policko))

        mozna_policka = [
            (radek, sloupec)
            for radek in range(self.VYSKA_POLI)
            for sloupec in range(self.SIRKA_POLI)
            if (radek, sloupec) not in zakazane_policka
        ]
        self.miny = set(random.sample(mozna_policka, self.POCET_MIN))

    def pocet_sousednich_min(self, radek: int, sloupec: int) -> int:
        """Spočítá miny v osmi okolních políčkách."""
        return sum(
            1
            for soused in self.sousede(radek, sloupec)
            if soused in self.miny
        )

    def odhal_policko(self, policko: tuple[int, int]) -> None:
        """Odkryje políčko, rozšíří prázdnou oblast a zkontroluje výhru."""
        if policko in self.vlajky or policko in self.odhalena:
            return

        radek, sloupec = policko
        if policko in self.miny:
            self.konec_hry = True
            self.zobraz_menu("KONEC HRY")
            return

        self.odhalena.add(policko)
        if self.pocet_sousednich_min(radek, sloupec) == 0:
            # Prázdná políčka nemají číslo ani miny v okolí; otevřou i sousedy,
            # aby hráč nemusel odkrývat velkou bezpečnou oblast po jednom kliknutí.
            for soused in self.sousede(radek, sloupec):
                if soused not in self.odhalena and soused not in self.vlajky:
                    self.odhal_policko(soused)

        pocet_neodhalenych = self.SIRKA_POLI * self.VYSKA_POLI - len(self.odhalena)
        if pocet_neodhalenych == self.POCET_MIN:
            self.konec_hry = True
            self.vitezstvi = True
            self.zobraz_menu("VYHRÁL JSI!")

    def prepni_vlajku(self, policko: tuple[int, int]) -> None:
        """Přidá nebo odebere vlajku; jejich počet nepřekročí počet min."""
        if policko in self.odhalena or self.konec_hry:
            return

        if policko in self.vlajky:
            self.vlajky.remove(policko)
        elif len(self.vlajky) < self.POCET_MIN:
            self.vlajky.add(policko)

    def recty_menu(self) -> dict[str, pygame.Rect]:
        """Vrátí oblasti tlačítek úrovní pro vykreslení a klikání."""
        return {
            "lehka": pygame.Rect(35, 115, 150, 100),
            "stredni": pygame.Rect(185, 115, 150, 100),
            "tezka": pygame.Rect(335, 115, 150, 100),
        }

    def vykresli_menu(self) -> None:
        """Vykreslí nabídku obtížnosti a předchozí výsledek."""
        self.okno.fill(BARVA_POZADI)

        nadpis = "ZVOL UROVEN"
        if self.prechozi_vysledek:
            nadpis = f"{self.prechozi_vysledek} - ZVOL NOVOU UROVEN"

        text_nadpisu = self.pismo_menu.render(nadpis, True, BARVA_TEXTU)
        self.okno.blit(
            text_nadpisu,
            text_nadpisu.get_rect(center=(SIRKA_MENU // 2, 42)),
        )

        for klice, obdelnik in self.recty_menu().items():
            nastaveni = UROVNE[klice]
            pygame.draw.rect(self.okno, BARVA_LISTY, obdelnik, border_radius=10)
            pygame.draw.rect(self.okno, BARVA_SKRYTO, obdelnik, 2, border_radius=10)

            nazev = self.pismo.render(nastaveni["nazev"], True, BARVA_TEXTU)
            popis = self.pismo_info.render(
                f"{nastaveni['sirky']} x {nastaveni['vysky']}  |  {nastaveni['miny']} min",
                True,
                BARVA_TEXTU,
            )
            cislo = self.pismo_info.render(
                "1" if klice == "lehka" else "2" if klice == "stredni" else "3",
                True,
                BARVA_VLAJKY,
            )
            self.okno.blit(nazev, nazev.get_rect(center=(obdelnik.centerx, obdelnik.top + 25)))
            self.okno.blit(popis, popis.get_rect(center=(obdelnik.centerx, obdelnik.top + 58)))
            self.okno.blit(cislo, cislo.get_rect(center=(obdelnik.centerx, obdelnik.bottom - 14)))

        pygame.display.flip()

    def zpracuj_udalosti(self) -> bool:
        """Zpracuje události okna; False znamená, že se má hra ukončit."""
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                return False

            if self.rezim == "menu":
                if udalost.type == pygame.KEYDOWN:
                    if udalost.key == pygame.K_ESCAPE:
                        return False
                    if udalost.key == pygame.K_1:
                        self.nastav_uroven("lehka")
                    elif udalost.key == pygame.K_2:
                        self.nastav_uroven("stredni")
                    elif udalost.key == pygame.K_3:
                        self.nastav_uroven("tezka")

                if udalost.type == pygame.MOUSEBUTTONDOWN and udalost.button == 1:
                    for klice, obdelnik in self.recty_menu().items():
                        if obdelnik.collidepoint(udalost.pos):
                            self.nastav_uroven(klice)
                            break
                continue

            if udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_ESCAPE:
                    return False
                if udalost.key in (pygame.K_r, pygame.K_SPACE):
                    self.zobraz_menu()

            if udalost.type == pygame.MOUSEBUTTONDOWN and not self.konec_hry:
                mysi_x, mysi_y = udalost.pos
                if mysi_y < VYSKA_LISTY:
                    continue

                sloupec = mysi_x // VELIKOST_POLICKA
                radek = (mysi_y - VYSKA_LISTY) // VELIKOST_POLICKA
                if not (0 <= radek < self.VYSKA_POLI and 0 <= sloupec < self.SIRKA_POLI):
                    continue

                policko = (radek, sloupec)
                if udalost.button == 1:
                    if self.prvni_klik:
                        self.vytvor_miny(policko)
                        self.prvni_klik = False
                    # Odhalením se musí pokračovat i po prvním kliknutí; jinak by
                    # se po jeho provedení žádná další políčka otevřít nedala.
                    self.odhal_policko(policko)
                elif udalost.button == 3:
                    self.prepni_vlajku(policko)

        return True

    def vykresli_policko(self, radek: int, sloupec: int) -> None:
        """Vykreslí jedno políčko včetně miny, vlajky nebo čísla."""
        policko = (radek, sloupec)
        x = sloupec * VELIKOST_POLICKA
        y = VYSKA_LISTY + radek * VELIKOST_POLICKA
        obdelnik = pygame.Rect(x, y, VELIKOST_POLICKA, VELIKOST_POLICKA)

        if policko in self.odhalena:
            pygame.draw.rect(self.okno, BARVA_ODHALENO, obdelnik)
        else:
            pygame.draw.rect(self.okno, BARVA_SKRYTO, obdelnik)

        pygame.draw.rect(self.okno, BARVA_MRIZKA, obdelnik, 1)

        if self.konec_hry and policko in self.miny:
            stred = obdelnik.center
            pygame.draw.circle(self.okno, BARVA_MINA, stred, 8)
        elif policko in self.vlajky:
            vrchol = (x + VELIKOST_POLICKA // 2, y + 7)
            dolni_vlevo = (x + 8, y + 24)
            dolni_vpravo = (x + 24, y + 24)
            pygame.draw.polygon(
                self.okno,
                BARVA_VLAJKY,
                [vrchol, dolni_vlevo, dolni_vpravo],
            )

        if policko in self.odhalena and policko not in self.miny:
            pocet = self.pocet_sousednich_min(radek, sloupec)
            if pocet > 0:
                text = self.pismo.render(str(pocet), True, BARVY_CISEL[pocet])
                umisteni = text.get_rect(center=obdelnik.center)
                self.okno.blit(text, umisteni)

    def vykresli(self) -> None:
        """Vykreslí aktuální nabídku nebo herní plochu."""
        if self.rezim == "menu":
            self.vykresli_menu()
            return

        self.okno.fill(BARVA_POZADI)
        pygame.draw.rect(
            self.okno,
            BARVA_LISTY,
            (0, 0, self.SIRKA_OKNA, VYSKA_LISTY),
        )

        pocet_vlajek = len(self.vlajky)
        stav = f"Miny: {self.POCET_MIN - pocet_vlajek}"
        if self.konec_hry:
            stav = "VYHRÁL JSI!" if self.vitezstvi else "KONEC HRY"

        barva_stavu = BARVA_TEXTU
        if self.vitezstvi:
            barva_stavu = BARVA_VITEZSTVI
        elif self.konec_hry:
            barva_stavu = BARVA_PROHRA

        text_stavu = self.pismo.render(stav, True, barva_stavu)
        self.okno.blit(
            text_stavu,
            text_stavu.get_rect(center=(self.SIRKA_OKNA // 2, VYSKA_LISTY // 2)),
        )

        for radek in range(self.VYSKA_POLI):
            for sloupec in range(self.SIRKA_POLI):
                self.vykresli_policko(radek, sloupec)

        if self.konec_hry:
            text = self.pismo_info.render(
                "R nebo MEZERNIK - nova hra | ESC - konec",
                True,
                BARVA_TEXTU,
            )
            pozadi = pygame.Surface((self.SIRKA_OKNA, 32), pygame.SRCALPHA)
            pozadi.fill((24, 24, 37, 220))
            pozadi_y = self.VYSKA_OKNA - 32
            self.okno.blit(pozadi, (0, pozadi_y))
            self.okno.blit(
                text,
                text.get_rect(center=(self.SIRKA_OKNA // 2, pozadi_y + 16)),
            )

        pygame.display.flip()

    def spust(self) -> None:
        """Spustí hlavní smyčku hry a po jejím ukončení zavře Pygame."""
        bezi = True
        while bezi:
            bezi = self.zpracuj_udalosti()
            self.vykresli()
            self.hodiny.tick(30)

        pygame.quit()
        sys.exit()


def hlavni() -> None:
    """Vytvoří hru a předá jí řízení programu."""
    hra = HraMinesweeper()
    hra.spust()


if __name__ == "__main__":
    hlavni()