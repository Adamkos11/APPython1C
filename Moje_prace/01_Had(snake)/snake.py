import random
import pygame

# Nastavení hry
SIRKA = 600
VYSKA = 400
VYSKA_LISTY = 44 
VELIKOST_POLICKA = 20
RYCHLOST_FPS = 9  # Počet kroků za sekundu (vyšší = rychlejší)

BARVA_POZADI = (30, 30, 46)
BARVA_LISTY = (24, 24, 37)
BARVA_HLAVY = (166, 227, 161)
BARVA_TELA = (64, 160, 43)
BARVA_JIDLA = (243, 139, 168)
BARVA_TEXTU = (205, 214, 244)

class HraHad:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Had (Snake) - Pygame")

        self.okno = pygame.display.set_mode((SIRKA, VYSKA + VYSKA_LISTY))
        self.hodiny = pygame.time.Clock()
        self.pismo_nadpis = pygame.font.SysFont("Segoe UI", 34, bold=True)
        self.pismo_info = pygame.font.SysFont("Segoe UI", 16)
        self.pismo_skore = pygame.font.SysFont("Segoe UI", 19, bold=True)
        self.bezi = True
        self.nejlepsi_skore = 0 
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
        self.smer = "vpravo"
        self.dalsi_smer = "vpravo"

        self.skore = 0
        self.konec_hry = False
        self.jidlo = self.vytvor_jidlo()

    def vytvor_jidlo(self) -> tuple[int, int]:
        """Vygeneruje jídlo na náhodné volné pozici mimo tělo hada."""
        sloupce = SIRKA // VELIKOST_POLICKA
        radky = VYSKA // VELIKOST_POLICKA
        obsazene = set(self.had)
        volna_policka = [
            (x * VELIKOST_POLICKA, y * VELIKOST_POLICKA)
            for x in range(sloupce)
            for y in range(radky)
            if (x * VELIKOST_POLICKA, y * VELIKOST_POLICKA) not in obsazene
        ]
        return random.choice(volna_policka) if volna_policka else (0, 0)

    def zmen_smer(self, novy_smer: str) -> None:
        """Změní směr pohybu, pokud nejde o otočení o 180 stupňů."""
        opacne_smery = {
            "nahoru": "dolu",
            "dolu": "nahoru",
            "vlevo": "vpravo",
            "vpravo": "vlevo",
        }
        if opacne_smery.get(novy_smer) != self.smer:
            self.dalsi_smer = novy_smer

    def zpracuj_udalosti(self) -> None:
        """Zpracuje vstupy z klávesnice a zavření okna."""
        klavesy_smeru = {
            pygame.K_UP: "nahoru",
            pygame.K_w: "nahoru",
            pygame.K_DOWN: "dolu",
            pygame.K_s: "dolu",
            pygame.K_LEFT: "vlevo",
            pygame.K_a: "vlevo",
            pygame.K_RIGHT: "vpravo",
            pygame.K_d: "vpravo",
        }

        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                self.bezi = False
            elif udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_ESCAPE:
                    self.bezi = False
                elif udalost.key in klavesy_smeru:
                    self.zmen_smer(klavesy_smeru[udalost.key])
                elif udalost.key in (pygame.K_SPACE, pygame.K_r) and self.konec_hry:
                    self.nova_hra()                   

    def krok(self) -> None:
        """Jeden logický krok hry."""
        if self.konec_hry:
            return
        self.smer = self.dalsi_smer
        hlava_x, hlava_y = self.had[0]

        pohyby = {
            "nahoru": (0, -VELIKOST_POLICKA),
            "dolu": (0, VELIKOST_POLICKA),
            "vlevo": (-VELIKOST_POLICKA, 0),
            "vpravo": (VELIKOST_POLICKA, 0),
        }
        posun_x, posun_y = pohyby[self.smer]
        nova_hlava = (hlava_x + posun_x, hlava_y + posun_y)

        # Kontrola nárazu do zdi nebo do vlastního těla
        naraz_do_zdi = not (0 <= nova_hlava[0] < SIRKA and 0 <= nova_hlava[1] < VYSKA)
        roste = nova_hlava == self.jidlo
        telo_ke_kontrole = self.had if roste else self.had[:-1]
        naraz_do_sebe = nova_hlava in telo_ke_kontrole

        if naraz_do_zdi or naraz_do_sebe:
            self.konec_hry = True
            return
        

        self.had.insert(0, nova_hlava)

        if roste:
            self.jidlo = self.vytvor_jidlo()
            self.skore += 1
            if self.skore > self.nejlepsi_skore:
                self.nejlepsi_skore = self.skore
        else:
            self.had.pop()

    def vykresli(self) -> None:
        """Vykreslí herní plochu."""
        self.okno.fill(BARVA_POZADI)
        # Horní lišta se skóre
        pygame.draw.rect(self.okno, BARVA_LISTY, (0, 0, SIRKA, VYSKA_LISTY))
        text_skore = self.pismo_skore.render(
            f"Skóre: {self.skore}  |  Nejlepší: {self.nejlepsi_skore}",
            True,
            BARVA_TEXTU,
        )
        umisteni_skore = text_skore.get_rect(center=(SIRKA // 2, VYSKA_LISTY // 2))
        self.okno.blit(text_skore, umisteni_skore)

     # Jídlo
        jidlo_x, jidlo_y = self.jidlo
        stred_jidla = (
            jidlo_x + VELIKOST_POLICKA // 2,
            VYSKA_LISTY + jidlo_y + VELIKOST_POLICKA // 2,
        )
        pygame.draw.circle(
            self.okno,
            BARVA_JIDLA,
            stred_jidla,
            VELIKOST_POLICKA // 2 - 2,
        )

        # Had
        for poradi, (x, y) in enumerate(self.had):
            barva = BARVA_HLAVY if poradi == 0 else BARVA_TELA
            obdelnik = pygame.Rect(
                x + 1,
                VYSKA_LISTY + y + 1,
                VELIKOST_POLICKA - 2,
                VELIKOST_POLICKA - 2,
            )
            pygame.draw.rect(self.okno, barva, obdelnik)

        # Obrazovka konce hry
        if self.konec_hry:
            nadpis = self.pismo_nadpis.render("KONEC HRY", True, BARVA_JIDLA)
            info = self.pismo_info.render(
                "Stiskni MEZERNÍK nebo R pro novou hru",
                True,
                BARVA_TEXTU,
            )
            stred_y = VYSKA_LISTY + VYSKA // 2
            self.okno.blit(nadpis, nadpis.get_rect(center=(SIRKA // 2, stred_y - 18)))
            self.okno.blit(info, info.get_rect(center=(SIRKA // 2, stred_y + 22)))

        pygame.display.flip()

    def spust(self) -> None:
        """Hlavní herní smyčka."""
        while self.bezi:
            self.zpracuj_udalosti()
            self.krok()
            self.vykresli()
            self.hodiny.tick(RYCHLOST_FPS)

        pygame.quit()


def hlavni() -> None:
    hra = HraHad()
    hra.spust()


if __name__ == "__main__":
    hlavni()