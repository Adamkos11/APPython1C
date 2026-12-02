import pygame

# Nastavení hry
SIRKA = 600
VYSKA = 400 
RYCHLOST_FPS = 9  # Počet kroků za sekundu (vyšší = rychlejší)
BARVA_POZADI = (30, 30, 46)
VELIKOST_POLICKA = 20
BARVA_HLAVY = (166, 227, 161)
BARVA_TELA = (64, 160, 43)

class HraHad:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Had (Snake) - Pygame")
        self.okno = pygame.display.set_mode((SIRKA, VYSKA))
        self.hodiny = pygame.time.Clock()
        self.bezi = True

        self.bezi = True
        self.nova_hra()

    def nova_hra(self) -> None:
        """Nastaví výchozí stav hry."""
        zacatek_x = (SIRKA // 2 // VELIKOST_POLICKA) * VELIKOST_POLICKA
        zacatek_y = (VYSKA // 2 // VELIKOST_POLICKA) * VELIKOST_POLICKA

        self.had = [
            (zacatek_x, zacatek_y),
            (zacatek_x - VELIKOST_POLICKA, zacatek_y),
            (zacatek_x - 2 * VELIKOST_POLICKA, zacatek_y),
        ]


    def zpracuj_udalosti(self) -> None:
        """Zpracuje vstupy z klávesnice a zavření okna."""
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                self.bezi = False
            elif udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_ESCAPE:
                    self.bezi = False
    def krok(self) -> None:
        """Jeden logický krok hry."""
        hlava_x, hlava_y = self.had[0]
        nova_hlava = (hlava_x + VELIKOST_POLICKA, hlava_y)

        self.had.insert(0, nova_hlava)
        self.had.pop()

    def vykresli(self) -> None:
        """Vykreslí herní plochu."""
        self.okno.fill(BARVA_POZADI)
                # Had
        for poradi, (x, y) in enumerate(self.had):
            barva = BARVA_HLAVY if poradi == 0 else BARVA_TELA
            obdelnik = pygame.Rect(
                x + 1,
                y + 1,
                VELIKOST_POLICKA - 2,
                VELIKOST_POLICKA - 2,
            )
            pygame.draw.rect(self.okno, barva, obdelnik)
        pygame.display.flip()

    def spust(self) -> None:
        """Hlavní herní smyčka."""
        while self.bezi:
            self.vykresli()
            self.krok()
            self.zpracuj_udalosti()
            self.hodiny.tick(RYCHLOST_FPS)

        pygame.quit()

if __name__ == "__main__":
    hra = HraHad()
    hra.spust()

