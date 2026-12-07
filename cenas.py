"""Renderizar tudo:  manim -r 1920,1080 --fps 30 -a cenas.py
Uma cena só:      manim -pql cenas.py Cena04Populacao
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import *

from conteudo import AUTORES, INSTITUICAO, REFERENCIAS, DURACOES
from estilo import *


class Cena01Abertura(CenaBase):
    DURACAO = DURACOES["Cena01Abertura"]

    def construct(self):
        colmeia = favo()
        self.play(LaggedStart(*[Create(c) for c in colmeia], lag_ratio=0.03, run_time=3.5))

        self.ate(4.3)
        pergunta = com_fundo(
            texto(r"Por que as abelhas\\constroem hexágonos?", 52, TEXTO, True)
        )
        self.play(
            colmeia.animate.set_stroke(opacity=0.22).set_fill(opacity=0.02),
            FadeIn(pergunta, scale=0.95),
            run_time=0.9,
        )

        self.ate(7.6)
        self.play(FadeOut(pergunta), run_time=0.5)

        self.ate(8.1)
        titulo = VGroup(
            texto(r"Modelagem Matemática", 64, TEXTO, True),
            texto(r"na Educação Básica", 44, TEXTO),
        ).arrange(DOWN, buff=0.25)
        subtitulo = texto(r"O caso das abelhas", 36, MEL, True)
        bloco = VGroup(titulo, subtitulo).arrange(DOWN, buff=0.5)
        cartaz = com_fundo(bloco)
        self.play(FadeIn(cartaz[0]), Write(titulo), run_time=1.6)

        self.ate(9.9)
        self.play(FadeIn(subtitulo, shift=UP * 0.2), run_time=0.8)
        self.encerrar()

def cartao_etapa(numero, titulo, descricao, cor):
    caixa = cartao(3.9, 3.5, cor)
    disco = VGroup(Circle(radius=0.42, color=cor, fill_color=cor, fill_opacity=1),
                   texto(str(numero), 34, FUNDO, True))
    disco[1].move_to(disco[0])
    t = texto(titulo, 30, TEXTO, True, largura=3.4)
    d = texto(descricao, 24, TEXTO_SUAVE, largura=3.4)
    VGroup(disco, t, d).arrange(DOWN, buff=0.3).move_to(caixa)
    return VGroup(caixa, disco, t, d)


class Cena02Introducao(CenaBase):
    DURACAO = DURACOES["Cena02Introducao"]

    def construct(self):
        real = no("Situação real", CIANO).move_to(LEFT * 4.4 + UP * 0.6)
        mat = no("Linguagem matemática", MEL).move_to(RIGHT * 4.4 + UP * 0.6)
        ponte = DoubleArrow(real.get_right(), mat.get_left(), buff=0.15,
                            color=TEXTO, stroke_width=5)
        rotulo = texto("Modelagem Matemática", 38, TEXTO, True).move_to(UP * 1.9)
        citacao = texto("(Bassanezi, 2002; Biembengut, 1999)", 22, TEXTO_SUAVE)
        citacao.next_to(ponte, DOWN, buff=0.25)
        topo = VGroup(real, mat, ponte, rotulo, citacao)

        self.ate(0.4)
        self.play(FadeIn(real, shift=RIGHT * 0.3), FadeIn(mat, shift=LEFT * 0.3), run_time=1.0)
        self.play(GrowArrow(ponte), run_time=0.8)
        self.play(Write(rotulo), run_time=1.0)
        self.ate(4.5)
        self.play(FadeIn(citacao), run_time=0.7)

        self.ate(7.0)
        self.play(topo.animate.scale(0.55).to_edge(UP, buff=0.4), run_time=1.2)

        etapas = [
            (1, "Interação", r"Reconhecimento do\\problema e\\familiarização\\com o tema", CIANO, 8.4),
            (2, "Matematização", r"Formulação de\\hipóteses,\\simplificação e\\resolução formal", MEL, 12.8),
            (3, "Modelo e validação", r"Interpretação da\\solução e avaliação\\da adequabilidade\\na realidade", CORAL, 16.8),
        ]
        cartoes = VGroup(*[cartao_etapa(n, t, d, c) for n, t, d, c, _ in etapas])
        cartoes.arrange(RIGHT, buff=0.4).move_to(DOWN * 0.6)
        for cartao_i, (*_, cue) in zip(cartoes, etapas):
            self.ate(cue)
            self.play(FadeIn(cartao_i, shift=UP * 0.3), run_time=1.0)

        self.ate(23.2)
        rodape = texto(
            r"Em cursos regulares com currículo fixo: \textbf{Modelação Matemática}",
            28, MEL,
        ).move_to(DOWN * 3.3)
        self.play(FadeIn(rodape, shift=UP * 0.2), run_time=1.0)
        self.encerrar()

def cartao_dado(valor_tex, legenda, cor):
    caixa = cartao(4.0, 2.7, cor)
    v = formula(valor_tex, 50, cor, largura=3.5)
    l = texto(legenda, 24, TEXTO_SUAVE, largura=3.5)
    VGroup(v, l).arrange(DOWN, buff=0.35).move_to(caixa)
    return VGroup(caixa, v, l)


class Cena03Esforco(CenaBase):
    DURACAO = DURACOES["Cena03Esforco"]

    def construct(self):
        cab = cabecalho("Esforço físico na coleta")
        self.play(FadeIn(cab, shift=RIGHT * 0.2), run_time=0.8)

        dados = VGroup(
            cartao_dado(r"24\,\mathrm{km/h}", r"velocidade da abelha\\campeira (aprox.)", CIANO),
            cartao_dado(r"0{,}5\,\mathrm{mg}", r"de mel consumidos\\por quilômetro", MEL),
            cartao_dado(r"40.000\,\mathrm{km}", r"voados para produzir\\1 litro de mel (aprox.)", CORAL),
        ).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.3)
        for cartao_i, cue in zip(dados, (1.0, 6.0, 11.2)):
            self.ate(cue)
            self.play(FadeIn(cartao_i, shift=UP * 0.3), run_time=0.8)

        self.ate(16.0)
        self.play(FadeOut(dados), run_time=0.8)

        self.ate(17.0)
        rotulo = texto("Regra de três simples", 30, TEXTO_SUAVE).move_to(UP * 2.7)
        regra = formula(
            r"0{,}5\,\mathrm{mg} &\longrightarrow 1\,\mathrm{km}\\"
            r"X &\longrightarrow 40.000\,\mathrm{km}", 54,
        ).move_to(UP * 0.9)
        self.play(FadeIn(rotulo), Write(regra), run_time=2.0)

        pos = DOWN * 1.4
        eq1 = formula(r"X=0{,}5\cdot 40.000", 56).move_to(pos)
        eq2 = formula(r"X=20.000\,\mathrm{mg}", 56).move_to(pos)
        eq3 = formula(r"X=20\,\mathrm{g}", 60, MEL).move_to(pos)
        nota = formula(r"1.000\,\mathrm{mg}=1\,\mathrm{g}", 30, TEXTO_SUAVE).move_to(DOWN * 2.5)

        self.ate(21.5)
        self.play(Write(eq1), run_time=1.5)
        self.ate(25.0)
        self.play(ReplacementTransform(eq1, eq2), run_time=1.2)
        self.ate(27.0)
        self.play(ReplacementTransform(eq2, eq3), FadeIn(nota), run_time=1.2)
        self.ate(28.5)
        self.play(Create(SurroundingRectangle(eq3, color=MEL, buff=0.25)), run_time=0.8)
        self.play(Indicate(eq3, color=MEL), run_time=1.0)

        self.ate(30.5)
        tags = VGroup(
            etiqueta("Razão e proporção"), etiqueta("Ordens de grandeza"),
            etiqueta("Educação Ambiental"),
        ).arrange(RIGHT, buff=0.4).move_to(DOWN * 3.4)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tags], lag_ratio=0.3), run_time=2.0)
        self.encerrar()

def ponto(eixos, t, p, cor, cheio=True):
    d = Dot(eixos.c2p(t, p), radius=0.09, color=cor)
    if not cheio:  # extremo aberto: o ponto não pertence ao intervalo
        d.set_fill(FUNDO, opacity=1).set_stroke(cor, width=3)
    return d


class Cena04Populacao(CenaBase):
    DURACAO = DURACOES["Cena04Populacao"]

    def construct(self):
        cab = cabecalho("Dinâmica populacional")
        # P(t) é desenhado em MILHARES de abelhas (eixo y), sem alterar o modelo.
        eixos = Axes(
            x_range=[0, 70, 10], y_range=[0, 90, 20], x_length=7.0, y_length=4.4,
            axis_config={"color": TEXTO_SUAVE, "include_numbers": True,
                         "font_size": 22, "stroke_width": 2},
            tips=False,
        ).move_to(RIGHT * 3.2 + DOWN * 0.5)
        rot_y = texto(r"$P(t)$ em milhares de abelhas", 22, TEXTO_SUAVE)
        rot_y.next_to(eixos.y_axis, UP, buff=0.15).align_to(eixos.y_axis, LEFT)
        rot_x = texto(r"$t$ (dias)", 22, TEXTO_SUAVE)
        rot_x.next_to(eixos.x_axis, DOWN, buff=0.1).align_to(eixos.x_axis, RIGHT)

        self.play(FadeIn(cab, shift=RIGHT * 0.2), Create(eixos), run_time=1.8)
        self.play(FadeIn(rot_x), FadeIn(rot_y), run_time=0.6)

        # --- Hipóteses do modelo ---
        def linha(valor, rotulo):
            return VGroup(texto(valor, 34, MEL, True), texto(rotulo, 24, TEXTO)).arrange(
                RIGHT, buff=0.3, aligned_edge=DOWN)

        linhas = [
            linha("10.000", "abelhas iniciais"),
            linha("40 dias", "de longevidade"),
            linha("21 dias", "de período larval"),
            linha("2.000", "ovos por dia (rainha)"),
        ]
        hip = VGroup(*linhas).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        ajustar(hip, 5.4).move_to(LEFT * 4.0 + UP * 0.5)
        for l, cue in zip(linhas, (5.2, 8.0, 11.0, 14.0)):
            self.ate(cue)
            self.play(FadeIn(l, shift=RIGHT * 0.3), run_time=0.8)

        # --- Trechos da função por partes ---
        trechos = [
            dict(f=lambda t: 10 - 0.25 * t, dom=(0, 21), cor=CORAL,
                 eq=r"P(t)=-250t+10.000", iv=r"0\leq t<21",
                 desc=r"mortalidade diária\\de 250 abelhas",
                 ini=(0, 10), fim=(21, 4.75)),
            dict(f=lambda t: 1.75 * t - 30, dom=(21, 41), cor=CIANO,
                 eq=r"P(t)=1.750t-30.000", iv=r"21\leq t<41",
                 desc=r"início dos nascimentos,\\saldo de 1.750 abelhas/dia",
                 ini=(21, 6.75), fim=(41, 41.75)),
            dict(f=lambda t: 2 * t - 40, dom=(41, 60), cor=MEL,
                 eq=r"P(t)=2.000t-40.000", iv=r"41\leq t<60",
                 desc=r"pleno crescimento\\populacional",
                 ini=(41, 42), fim=(60, 80)),
            dict(f=lambda t: 80, dom=(60, 70), cor=VIOLETA,
                 eq=r"P(t)=80.000", iv=r"t\geq 60",
                 desc=r"equilíbrio populacional\\proposto",
                 ini=(60, 80), fim=None),
        ]
        pos_eq = RIGHT * 3.2 + UP * 2.95
        pos_leg = LEFT * 4.0 + DOWN * 2.5
        eq_atual = leg_atual = None

        for tr, cue in zip(trechos, (17.5, 26.8, 35.0, 38.0)):
            self.ate(cue)
            cor = tr["cor"]
            eq = formula(tr["eq"], 40, cor).move_to(pos_eq)
            leg = VGroup(formula(tr["iv"], 32, cor), texto(tr["desc"], 24, TEXTO)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.2)
            ajustar(leg, 5.4).move_to(pos_leg)
            curva = eixos.plot(tr["f"], x_range=list(tr["dom"]), color=cor, stroke_width=6)
            marcas = VGroup(ponto(eixos, *tr["ini"], cor, True))
            if tr["fim"]:
                marcas.add(ponto(eixos, *tr["fim"], cor, False))

            entrada = [Write(eq) if eq_atual is None else ReplacementTransform(eq_atual, eq),
                       FadeIn(leg)]
            if leg_atual is not None:
                entrada.append(FadeOut(leg_atual))
            self.play(*entrada, run_time=0.9)
            self.play(Create(curva), run_time=1.6 if cue < 38 else 1.0)
            self.play(FadeIn(marcas), run_time=0.4)
            eq_atual, leg_atual = eq, leg

        # --- Significado geométrico: inclinação = taxa de variação ---
        self.ate(40.4)
        self.play(FadeOut(hip), FadeOut(leg_atual), run_time=0.8)

        A, B, C = eixos.c2p(24, 12), eixos.c2p(38, 12), eixos.c2p(38, 36.5)
        theta = Line(A, C).get_angle()
        inclinacao = VGroup(
            DashedLine(A, B, color=TEXTO, stroke_width=3),
            DashedLine(B, C, color=TEXTO, stroke_width=3),
            Angle(Line(A, B), Line(A, C), radius=0.6, color=TEXTO),
            formula(r"\Delta t", 28).next_to((A + B) / 2, DOWN, buff=0.12),
            formula(r"\Delta P", 28).next_to((B + C) / 2, RIGHT, buff=0.12),
            formula(r"\alpha", 28).move_to(A + 0.95 * np.array([np.cos(theta / 2), np.sin(theta / 2), 0])),
        )
        m1 = formula(r"m=\frac{\Delta P}{\Delta t}=\tan\alpha", 40, CIANO).move_to(LEFT * 4.0 + UP * 0.9)
        m2 = formula(r"m=1.750\ \mathrm{abelhas/dia}", 34).move_to(LEFT * 4.0 + DOWN * 0.3)
        nota = texto(r"taxa de variação média =\\coeficiente angular da reta", 22, TEXTO_SUAVE)
        nota.move_to(LEFT * 4.0 + DOWN * 1.4)

        self.ate(41.4)
        self.play(Create(inclinacao), run_time=1.6)
        self.ate(43.2)
        self.play(Write(m1), run_time=1.4)
        self.ate(44.8)
        self.play(Write(m2), FadeIn(nota), run_time=1.2)

        # --- Validação: descontinuidades do modelo fornecido ---
        self.ate(46.2)
        self.play(FadeOut(VGroup(inclinacao, m1, m2, nota)), run_time=0.8)
        circ1 = Circle(radius=0.3, color=CORAL, stroke_width=4).move_to(eixos.c2p(21, 5.75))
        circ2 = Circle(radius=0.3, color=CORAL, stroke_width=4).move_to(eixos.c2p(41, 41.9))
        validacao = VGroup(
            texto(r"Validação:\\descontinuidades", 30, CORAL, True),
            formula(r"t=21:\ 4.750\neq 6.750", 34),
            formula(r"t=41:\ 41.750\neq 42.000", 34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(LEFT * 4.0 + UP * 0.3)
        self.play(Create(circ1), Create(circ2), run_time=1.0)
        self.play(FadeIn(validacao, shift=RIGHT * 0.3), run_time=1.0)
        self.encerrar()

class Cena05Requebrado(CenaBase):
    DURACAO = DURACOES["Cena05Requebrado"]

    def construct(self):
        cab = cabecalho("A dança do requebrado")
        self.play(FadeIn(cab, shift=RIGHT * 0.2), run_time=0.8)

        centro = UP * 0.8
        eq1 = formula(r"y=967{,}74\,x-1919{,}35", 60).move_to(centro)
        legenda = texto(
            r"$x$: duração do circuito (s por volta) \quad $y$: distância percorrida (m)",
            26, TEXTO_SUAVE).move_to(DOWN * 0.6)
        self.ate(0.9)
        self.play(Write(eq1), run_time=2.0)
        self.ate(3.6)
        self.play(FadeIn(legenda), run_time=0.8)

        self.ate(7.0)
        eq2 = formula(r"y=967{,}74\cdot 3-1919{,}35", 60).move_to(centro)
        x3 = formula(r"x=3\ \mathrm{s/volta}", 34, MEL).move_to(DOWN * 0.6)
        self.play(TransformMatchingTex(eq1, eq2), FadeOut(legenda), FadeIn(x3), run_time=1.4)

        self.ate(11.8)
        eq3 = formula(r"y\approx 983{,}87\,\mathrm{m}", 64, MEL).move_to(centro)
        self.play(ReplacementTransform(eq2, eq3), run_time=1.2)
        caixa = SurroundingRectangle(eq3, color=MEL, buff=0.25)
        self.play(Create(caixa), run_time=0.8)

        # --- Coluna esquerda: decomposição vetorial ---
        l_r = formula(r"r=983{,}87\,\mathrm{m}", 38, MEL)
        l_t = formula(r"\theta=30^\circ", 38, CIANO)
        l_y1 = formula(r"y=r\,\operatorname{sen}(30^\circ)", 36)
        l_y2 = formula(r"y\approx 491{,}93\,\mathrm{m}", 36, MEL)
        l_x1 = formula(r"x=r\cos(30^\circ)", 36)
        l_x2 = formula(r"x\approx 852{,}05\,\mathrm{m}", 36, MEL)
        coluna = VGroup(l_r, l_t, l_y1, l_y2, l_x1, l_x2).arrange(
            DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 4.1 + DOWN * 0.2)

        eixos = Axes(
            x_range=[0, 1000, 250], y_range=[0, 600, 200], x_length=6.4, y_length=3.9,
            axis_config={"color": TEXTO_SUAVE, "include_numbers": True,
                         "font_size": 20, "stroke_width": 2},
            tips=False,
        ).move_to(RIGHT * 3.2 + DOWN * 0.3)
        rot_x = texto(r"$x$ (m)", 22, TEXTO_SUAVE).next_to(eixos.x_axis, DOWN, buff=0.1).align_to(eixos.x_axis, RIGHT)
        rot_y = texto(r"$y$ (m)", 22, TEXTO_SUAVE).next_to(eixos.y_axis, UP, buff=0.15).align_to(eixos.y_axis, LEFT)

        self.ate(16.8)
        self.play(FadeOut(x3), FadeOut(caixa), ReplacementTransform(eq3, l_r),
                  Create(eixos), FadeIn(rot_x), FadeIn(rot_y), run_time=1.4)

        O = eixos.c2p(0, 0)
        P = eixos.c2p(852.05, 491.93)
        vetor = Arrow(O, P, buff=0, color=MEL, stroke_width=6)
        normal = np.array([-np.sin(np.pi / 6), np.cos(np.pi / 6), 0])
        lab_r = formula("r", 34, MEL).move_to((O + P) / 2 + normal * 0.35)
        self.ate(17.8)
        self.play(GrowArrow(vetor), FadeIn(lab_r), run_time=1.0)

        arco = Angle(Line(O, eixos.c2p(1000, 0)), Line(O, P), radius=1.0, color=CIANO)
        lab_t = formula(r"\theta", 30, CIANO).move_to(O + 1.4 * np.array([np.cos(np.pi / 12), np.sin(np.pi / 12), 0]))
        self.ate(19.5)
        self.play(Write(l_t), Create(arco), FadeIn(lab_t), run_time=1.2)

        projecoes = eixos.get_lines_to_point(P, color=TEXTO_SUAVE)
        self.ate(22.0)
        self.play(Write(l_y1), Create(projecoes), run_time=1.2)
        self.ate(23.3)
        self.play(Write(l_y2), run_time=1.0)
        self.ate(24.6)
        self.play(Write(l_x1), run_time=1.0)
        self.ate(25.9)
        self.play(Write(l_x2), run_time=1.0)

        self.ate(28.0)
        nota = texto(r"ângulo medido a partir do eixo Sul", 24, TEXTO_SUAVE).move_to(DOWN * 3.5)
        self.play(FadeIn(nota), run_time=0.8)
        self.encerrar()



class Cena06Favo(CenaBase):
    DURACAO = DURACOES["Cena06Favo"]
    AREA = 4.0  

    def poligono(self, n, cor, nome, x):
        R = np.sqrt(2 * self.AREA / (n * np.sin(2 * np.pi / n)))
        angulo = {3: PI / 2, 4: PI / 4, 6: 0}[n]
        forma = RegularPolygon(n=n, radius=R, start_angle=angulo, color=cor,
                               fill_opacity=0.15, stroke_width=4)
        forma.move_to(RIGHT * x + DOWN * 0.5)
        rotulo = texto(nome, 26, TEXTO).move_to(RIGHT * x + DOWN * 2.3)
        perimetro_unitario = n * 2 * R * np.sin(np.pi / n) / np.sqrt(self.AREA)  # para área = 1
        valor = f"{perimetro_unitario:.2f}".replace(".", "{,}")
        perim = formula(rf"P\approx {valor}", 36, cor).move_to(RIGHT * x + DOWN * 3.0)
        return forma, rotulo, perim

    def construct(self):
        cab = cabecalho("Geometria do favo")
        self.play(FadeIn(cab, shift=RIGHT * 0.2), run_time=0.8)

        pergunta = texto(r"Por que os alvéolos têm formato\\de prisma hexagonal regular?",
                         38, TEXTO, True).move_to(UP * 2.2)
        self.ate(0.9)
        self.play(Write(pergunta), run_time=1.8)

        tri = self.poligono(3, CIANO, "Triângulo equilátero", -4.4)
        qua = self.poligono(4, VIOLETA, "Quadrado", 0.0)
        hexa = self.poligono(6, MEL, "Hexágono regular", 4.4)
        for (forma, rotulo, _), cue in zip((tri, qua, hexa), (4.0, 5.0, 6.0)):
            self.ate(cue)
            self.play(Create(forma), FadeIn(rotulo), run_time=0.9)

        self.ate(8.5)
        legenda = texto(r"perímetro para área igual a 1", 22, TEXTO_SUAVE).move_to(DOWN * 3.65)
        self.play(LaggedStart(*[FadeIn(p[2], shift=UP * 0.2) for p in (tri, qua, hexa)],
                              lag_ratio=0.4), FadeIn(legenda), run_time=2.0)

        self.ate(11.5)
        self.play(Circumscribe(hexa[0], color=MEL, run_time=1.2),
                  tri[0].animate.set_stroke(opacity=0.35).set_fill(opacity=0.04),
                  qua[0].animate.set_stroke(opacity=0.35).set_fill(opacity=0.04))

        self.ate(14.0)
        resposta = texto(r"\textbf{Hexágono regular}: menos perímetro, menos material",
                         34, MEL).move_to(UP * 2.2)
        self.play(ReplacementTransform(pergunta, resposta), FadeOut(legenda), run_time=1.2)

        self.ate(16.5)
        tags = VGroup(
            etiqueta("otimização do espaço", MEL, 22),
            etiqueta("aproveitamento de materiais", MEL, 22),
            etiqueta("eficiência energética", MEL, 22),
        ).arrange(RIGHT, buff=0.35).move_to(DOWN * 3.65)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tags], lag_ratio=0.3), run_time=1.8)
        self.encerrar()

def cartao_sintese(titulo, conteudo, cor):
    caixa = cartao(3.0, 2.4, cor)
    t = texto(titulo, 24, cor, True, largura=2.6)
    ajustar(conteudo, 2.6)
    VGroup(t, conteudo).arrange(DOWN, buff=0.4).move_to(caixa)
    return VGroup(caixa, t, conteudo)


class Cena07Sintese(CenaBase):
    DURACAO = DURACOES["Cena07Sintese"]

    def construct(self):
        cab = cabecalho("Síntese")
        self.play(FadeIn(cab, shift=RIGHT * 0.2), run_time=0.8)

        cartoes = VGroup(
            cartao_sintese("Coleta de alimento", formula(r"X=20\,\mathrm{g}", 40), CIANO),
            cartao_sintese("Dinâmica da colmeia", formula(r"P(60)=80.000", 36), CORAL),
            cartao_sintese("Requebrado", formula(r"y\approx 983{,}87\,\mathrm{m}", 34), MEL),
            cartao_sintese("Favo de mel", texto("hexágono regular", 28, TEXTO, True), VIOLETA),
        ).arrange(RIGHT, buff=0.3).move_to(UP * 0.6)
        for c, cue in zip(cartoes, (1.2, 3.2, 5.0, 6.6)):
            self.ate(cue)
            self.play(FadeIn(c, shift=UP * 0.3), run_time=0.8)

        self.ate(8.5)
        mensagem = texto(
            r"Transformar temas do cotidiano em\\investigação científica e reflexão sociocrítica",
            36, TEXTO, True).move_to(DOWN * 2.2)
        fonte = texto("(D'Ambrosio, 1991; Bean, 2001)", 22, TEXTO_SUAVE).next_to(mensagem, DOWN, buff=0.3)
        self.play(Write(mensagem), run_time=2.2)
        self.play(FadeIn(fonte), run_time=0.6)
        self.encerrar()



class Cena08Creditos(CenaBase):
    DURACAO = DURACOES["Cena08Creditos"]

    def construct(self):
        if any(a.startswith("Autor ") for a in AUTORES):
            print("[AVISO] Os autores ainda são os nomes provisórios de conteudo.py")

        rotulo = texto("Autores", 30, MEL, True)
        nomes = VGroup(*[texto(a, 40, TEXTO, True) for a in AUTORES]).arrange(DOWN, buff=0.3)
        inst = texto(INSTITUICAO, 28, TEXTO_SUAVE)
        bloco = VGroup(rotulo, nomes, inst).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        self.ate(0.5)
        self.play(FadeIn(rotulo), run_time=0.7)
        self.ate(1.2)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in nomes], lag_ratio=0.4), run_time=2.0)
        self.ate(3.8)
        self.play(FadeIn(inst), run_time=0.8)
        self.ate(7.2)
        self.play(FadeOut(bloco), run_time=0.7)

        cab = cabecalho("Referências bibliográficas")
        def tela(refs):
            return VGroup(*[paragrafo(r, 14, 24) for r in refs]).arrange(
                DOWN, aligned_edge=LEFT, buff=0.45).move_to(DOWN * 0.3)

        parte1, parte2 = tela(REFERENCIAS[:3]), tela(REFERENCIAS[3:])
        self.ate(8.2)
        self.play(FadeIn(cab, shift=RIGHT * 0.2), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in parte1], lag_ratio=0.5), run_time=1.8)
        self.ate(15.0)
        self.play(FadeOut(parte1), run_time=0.6)
        self.ate(15.8)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in parte2], lag_ratio=0.5), run_time=1.8)
        self.encerrar()
