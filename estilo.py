import numpy as np
from manim import *

# ----------------------------- Paleta -----------------------------
FUNDO = "#0B1020"
PAINEL = "#151C33"
TEXTO = "#E8ECF4"
TEXTO_SUAVE = "#98A3BD"
MEL = "#F5B83D"
CIANO = "#4FD1C5"
CORAL = "#FF6B6B"
VIOLETA = "#A78BFA"

config.background_color = FUNDO

LARGURA_MAX = 12.6   
ALTURA_MAX = 6.8
FADE_FINAL = 0.8


# ------------------------- Utilitários de texto -------------------------
def ajustar(mob, largura=LARGURA_MAX, altura=ALTURA_MAX):
    """Reduz o objeto (nunca amplia) para caber na área segura."""
    if mob.width > largura:
        mob.scale_to_fit_width(largura)
    if mob.height > altura:
        mob.scale_to_fit_height(altura)
    return mob


def texto(conteudo, tamanho=34, cor=TEXTO, negrito=False, largura=LARGURA_MAX):
    estilo = r"\sffamily\bfseries " if negrito else r"\sffamily "
    return ajustar(Tex(estilo + conteudo, font_size=tamanho, color=cor), largura)


def formula(conteudo, tamanho=44, cor=TEXTO, largura=LARGURA_MAX):
    return ajustar(MathTex(conteudo, font_size=tamanho, color=cor), largura)


def paragrafo(conteudo, largura_cm=14, tamanho=24, cor=TEXTO):
    """Texto corrido com quebra automática de linha (usado nas referências)."""
    corpo = (
        r"\begin{minipage}{" + str(largura_cm) + r"cm}\raggedright\sffamily "
        + conteudo + r"\end{minipage}"
    )
    return ajustar(Tex(corpo, tex_environment=None, font_size=tamanho, color=cor))


# ------------------------- Componentes visuais -------------------------
def com_fundo(mob, buff=0.5, opacidade=0.9):
    """Painel escuro atrás do objeto, para legibilidade sobre o favo."""
    painel = SurroundingRectangle(
        mob, buff=buff, corner_radius=0.3, stroke_width=0,
        fill_color=FUNDO, fill_opacity=opacidade,
    )
    return VGroup(painel, mob)


def cabecalho(titulo):
    t = texto(titulo, 30, MEL, negrito=True)
    linha = Line(ORIGIN, RIGHT * 1.2, color=MEL, stroke_width=4)
    grupo = VGroup(t, linha).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    return grupo.to_corner(UL, buff=0.5)


def cartao(largura, altura, cor=CIANO):
    return RoundedRectangle(
        corner_radius=0.2, width=largura, height=altura,
        stroke_color=cor, stroke_width=2.5, fill_color=PAINEL, fill_opacity=0.9,
    )


def no(rotulo, cor, largura=4.2, tamanho=32):
    t = texto(rotulo, tamanho, TEXTO, True, largura=largura - 0.4)
    caixa = RoundedRectangle(
        corner_radius=0.25, width=largura, height=t.height + 0.7,
        stroke_color=cor, stroke_width=3, fill_color=PAINEL, fill_opacity=0.9,
    )
    t.move_to(caixa)
    return VGroup(caixa, t)


def etiqueta(rotulo, cor=MEL, tamanho=24):
    t = texto(rotulo, tamanho, cor)
    caixa = SurroundingRectangle(t, buff=0.18, corner_radius=0.2, color=cor, stroke_width=2)
    return VGroup(caixa, t)


def favo(raio=0.7, colunas=7, linhas=4, cor=MEL):
    """Malha de hexágonos regulares, ordenada do centro para fora."""
    dx = 1.5 * raio
    dy = np.sqrt(3) * raio
    celulas = []
    for i in range(-colunas, colunas + 1):
        for j in range(-linhas, linhas + 1):
            deslocamento = dy / 2 if i % 2 else 0
            centro = np.array([i * dx, j * dy + deslocamento, 0])
            hexagono = RegularPolygon(
                n=6, radius=raio * 0.94, start_angle=0,
                color=cor, stroke_width=1.6, fill_opacity=0.05,
            ).move_to(centro)
            celulas.append(hexagono)
    celulas.sort(key=lambda m: np.linalg.norm(m.get_center()))
    return VGroup(*celulas)


# ------------------------- Cena base -------------------------
class CenaBase(Scene):
    """Cada cena tem duração fixa (DURACAO). `ate()` sincroniza com a narração
    e `encerrar()` completa o tempo restante e faz o fade final."""

    DURACAO = 10.0

    def ate(self, segundos):
        falta = segundos - self.renderer.time
        if falta > 0.02:
            self.wait(falta)

    def encerrar(self):
        restante = self.DURACAO - FADE_FINAL - self.renderer.time
        if restante < 0:
            print(f"[AVISO] {type(self).__name__}: conteúdo excede em {-restante:.2f} s "
                  f"(ajuste os tempos em cenas.py)")
        else:
            self.wait(restante)
        if self.mobjects:
            self.play(FadeOut(*self.mobjects), run_time=FADE_FINAL)
