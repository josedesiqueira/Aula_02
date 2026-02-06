from manim import *


# Para executar esta animação, salve o código como um arquivo .py e execute no terminal:
# manim -pql bijecao_manimce.py Bijecao

class Bijecao(Scene):
    def construct(self):

        # --- Cena 1: Introdução ---
        #self.intro()

        # --- Cena 2: Bijeção Ovelhas e Pedras ---
        self.bijecao_ovelhas_pedras()

        # --- Cena 3: Introdução da Inversa ---
        self.intro_inversa()

        # --- Cena 4: Função Inversa ---
        self.inversa()

        # --- Cena 5: Conclusão ---
        #self.conclusao()

    def intro(self):
        # Cria o texto da pergunta inicial
        questao = Text(
            "Evidências arqueológicas indicam: um dos motivos da\n"
            "existência dos números ou seu conceito foram inventados pela\n"
            "necessidade de ter noção de pertences.\n"
            "Pense, de que maneira um pastor de\n"
            "ovelhas primitivo pode ter noções sobre seu rebanho?",
            font_size=30
        ).move_to(UP)
        self.play(Write(questao))
        self.wait(5)

        # Cria o texto da resposta
        resposta = Text(
            "Uma possibilidade é utilizar de objetos.\n"
            "Por exemplo, realizar uma bijeção entre a quantidade de\n"
            "ovelhas e pedras. Veja a seguir.",
            font_size=30
        ).next_to(questao, DOWN, buff=0.5)
        self.play(Write(resposta))
        self.wait(5)

        # Agrupa os textos e os remove da cena com uma animação
        self.play(FadeOut(VGroup(questao, resposta)))

    def bijecao_ovelhas_pedras(self):
        # Cria as elipses para representar os conjuntos
        e1 = Ellipse(width=2.5, height=4.5, color=WHITE)
        e2 = Ellipse(width=2.5, height=4.5, color=WHITE)
        conjuntos = VGroup(e1, e2).arrange(RIGHT, buff=4)

        # Cria os pontos (ovelhas e pedras)
        ovelhas_dots = VGroup(*[Dot(color=BLUE).move_to(e1.get_center() + UP * (2.5 - i)) for i in range(1,5)])
        pedras_dots = VGroup(*[Dot(color=YELLOW).move_to(e2.get_center() + UP * (2.5 - i)) for i in range(1,5)])
        # Títulos dos conjuntos
        titulo_ovelhas = Text("Ovelhas", font_size=30).next_to(e1, UP)
        titulo_pedras = Text("Pedras", font_size=30).next_to(e2, UP)

        # Rótulo da função
        rotulo_funcao = Tex("f", font_size=48, color=RED).next_to(conjuntos, UP, buff=0.5)

        self.play(
            LaggedStart(
                DrawBorderThenFill(conjuntos),
                Write(titulo_ovelhas),
                Write(titulo_pedras),
                lag_ratio=0.5
            )
        )
        self.play(
            LaggedStart(
                *[FadeIn(dot, scale=0.5) for dot in ovelhas_dots],
                *[FadeIn(dot, scale=0.5) for dot in pedras_dots],
                lag_ratio=0.1
            )
        )
        self.wait(1)
        self.play(Write(rotulo_funcao))

        # Cria as setas da bijeção
        setas = VGroup()
        for i in range(4):
            seta = CurvedArrow(
                ovelhas_dots[i].get_right(),
                pedras_dots[i].get_left(),
                angle=-PI / 6,
                color=WHITE
            )
            setas.add(seta)

        self.play(Create(setas), run_time=2)
        self.wait(2)

        # Texto de definição
        definicao = Text(
            "Conforme as ovelhas chegam, adicionamos uma pedra para representá-la.\n"
            "A quantidade de pedras deve ser igual à de ovelhas e vice-versa.",
            font_size=24
        ).to_edge(DOWN)
        self.play(Write(definicao))
        self.wait(5)

        # Agrupa todos os elementos para removê-los da cena
        cena_completa = VGroup(conjuntos, ovelhas_dots, pedras_dots, titulo_ovelhas, titulo_pedras, rotulo_funcao,
                               setas, definicao)
        self.play(FadeOut(cena_completa))

    def intro_inversa(self):
        # Texto de introdução à função inversa
        intro_inversa_texto = Text(
            "Essa função é bijetiva.\n"
            "Isto é, há uma correspondência um-para-um entre o número de ovelhas\n"
            "e pedras. Podemos verificar isso tomando a inversa.\n"
            "Observe:",
            font_size=30
        ).center()
        self.play(Write(intro_inversa_texto))
        self.wait(5)
        self.play(FadeOut(intro_inversa_texto))

    def inversa(self):
        # Recria os elementos visuais da cena anterior
        e1 = Ellipse(width=2.5, height=4.5, color=WHITE)
        e2 = Ellipse(width=2.5, height=4.5, color=WHITE)
        conjuntos = VGroup(e1, e2).arrange(RIGHT, buff=4)
        ovelhas_dots = VGroup(*[Dot(color=BLUE).move_to(e1.get_center() + UP * (2.5 - i)) for i in range(1,5)])
        pedras_dots = VGroup(*[Dot(color=YELLOW).move_to(e2.get_center() + UP * (2.5 - i)) for i in range(1,5)])
        titulo_ovelhas = Text("Ovelhas", font_size=30).next_to(e1, UP)
        titulo_pedras = Text("Pedras", font_size=30).next_to(e2, UP)

        # Rótulo da função inversa
        rotulo_inversa = Tex("$f^{-1}$", font_size=48, color=RED).next_to(conjuntos, UP, buff=0.5)

        self.add(conjuntos, ovelhas_dots, pedras_dots, titulo_ovelhas, titulo_pedras)
        self.play(Write(rotulo_inversa))
        self.wait(2)

        # Cria as setas da função inversa
        setas_inversas = VGroup()
        for i in range(4):
            seta = CurvedArrow(
                pedras_dots[i].get_left(),
                ovelhas_dots[i].get_right(),
                angle=PI / 6,
                color=WHITE
            )
            setas_inversas.add(seta)

        self.play(Create(setas_inversas), run_time=2)
        self.wait(4)

        # Agrupa e remove os elementos da cena
        cena_completa = VGroup(conjuntos, ovelhas_dots, pedras_dots, titulo_ovelhas, titulo_pedras, rotulo_inversa,
                               setas_inversas)
        self.play(FadeOut(cena_completa))

    def conclusao(self):
        # Texto de conclusão
        texto_final = Text(
            "Por meio das funções bijetivas, foi possível criar as ideias de\n"
            "números como as conhecemos, permitindo uma revolução na maneira\n"
            "de se interagir com o mundo.",
            font_size=30
        ).center()

        self.play(Write(texto_final))
        self.wait(8)
        self.play(FadeOut(texto_final))
