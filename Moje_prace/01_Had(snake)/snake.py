import pygame

# Nastavení hry
SIRKA = 600
VYSKA = 400
RYCHLOST_FPS = 9  # Počet kroků za sekundu (vyšší = rychlejší)

class HraHad:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Had (Snake) - Pygame")
        self.okno = pygame.display.set_mode((SIRKA, VYSKA))
        self.hodiny = pygame.time.Clock()
        self.bezi = True

    def zpracuj_udalosti(self) -> None:
        """Zpracuje vstupy z klávesnice a zavření okna."""
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                self.bezi = False
            elif udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_ESCAPE:
                    self.bezi = False

    def spust(self) -> None:
        """Hlavní herní smyčka."""
        while self.bezi:
            self.zpracuj_udalosti()
            self.hodiny.tick(RYCHLOST_FPS)

        pygame.quit()

if __name__ == "__main__":
    hra = HraHad()
    hra.spust()

