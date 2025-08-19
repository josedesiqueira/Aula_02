from manimlib import *
from numpy import array

class Bijecao(Scene):

    def intro(self):
        questao = Text("Evidências arqueológicas indicam: um dos motivos da\n"
                            "existência dos números ou seu conceito foram inventados pela\n"
                            "necessidade de ter noção de pertences.\n"
                            "Pense, de que maneira um pastor de\n"
                            "ovelhas primitivo pode ter noções sobre seu rebanho?",
                            font_size=30).move_to((0, 1, 0))
        self.play(Write(questao))
        self.wait(10)

        resposta = Text("Uma possibilidade é utilizar de objetos.\n"
                             "Por exemplo, realizar uma bijeção entre a quantidade de\n"
                             "ovelhas e pedras. Veja no próximo slide.",
                             font_size=30).next_to(questao, DOWN)
        self.play(Write(resposta))
        self.wait(10)

    def bijecao_ovelhas_pedras(self):

        e1 = Ellipse(width=2, height=6, color=WHITE, fill_opacity=0)
        e2 = Ellipse(width=2, height=6, color=WHITE, fill_opacity=0)

        pontos = []
        for i in range(1, 6):
            pontos.append(Dot(color=WHITE, radius=0.08).move_to((-3, 3 - i, 0)))
            pontos.append(Dot(color=WHITE, radius=0.08).move_to((3, 3 - i, 0)))
        self.add(Group(e1, e2).arrange(buff=4))

        for p in pontos:
            self.add(p)

        x = Text("Ovelhas", font_size=30).to_edge(UP).to_edge(LEFT, buff=4)
        y = Text("Pedras", font_size=30).to_edge(UP).to_edge(RIGHT, buff=4)
        fx = Text("f(x)", font_size=30, slant="ITALIC", color=RED).to_edge(UP, buff=1)
        self.add(x, y)

        self.wait(2)

        self.add(fx)
        for f in range(1, 6):
            flecha = (CurvedArrow(array([-2.8, 3 - f, 0]), array([2.8, 3 - f, 0]), angle=-PI/6, color=WHITE))
            mais1esq = Text(text="+1", font_size=15).move_to((-3, 2.8 - f, 0))
            mais1dir = Text(text="+1", font_size=15).move_to((3, 2.8 - f, 0))
            # flecha = GrowArrow(Arrow(((-2.8, 3 - f, 0), (2.8, 3 - f, 0), color=WHITE))
            self.add(mais1esq)
            self.play(ShowCreation(flecha))
            self.add(mais1dir)
            self.wait(0.2)

        self.wait(2)

        definicao = Text("Conforme as ovelhas chegam, adicionamos uma pedra para representá-la.\n"
                         "Portanto, a quantidade de pedras deve ser igual à de ovelhas e vice-versa.",
                         font_size=24).to_edge(DOWN)
        self.play(Write(definicao))

        self.wait(8)

    def intro_inversa(self):
        intro_inversa = Text("Essa função é bijetiva. \n"
                       "Isto é, há uma correspondência um pra um entre o número de ovelhas\n"
                       "e pedras e vice versa. Podemos verificar isso tomando a inversa.\n"
                       "Observe:", font_size=30).move_to((0, 1, 0))
        self.play(Write(intro_inversa))

        self.wait(8)

    def inversa(self):

        e1 = Ellipse(width=2, height=6, color=WHITE, fill_opacity=0)
        e2 = Ellipse(width=2, height=6, color=WHITE, fill_opacity=0)

        pontos = []
        for i in range(1, 6):
            pontos.append(Dot(color=WHITE, radius=0.08).move_to((-3, 3 - i, 0)))
            pontos.append(Dot(color=WHITE, radius=0.08).move_to((3, 3 - i, 0)))
        self.add(Group(e1, e2).arrange(buff=4))

        for p in pontos:
            self.add(p)

        x = Text("Ovelhas", font_size=30).to_edge(UP).to_edge(LEFT, buff=4)
        y = Text("Pedras", font_size=30).to_edge(UP).to_edge(RIGHT, buff=4)
        fx = Text("f⁻¹(x)", font_size=30, slant="ITALIC", color=RED).to_edge(UP, buff=1)
        self.add(x, y)

        self.wait(2)

        self.add(fx)
        for f in range(1, 6):
            flecha = (CurvedArrow(array([2.8, 3 - f, 0]), array([-2.8, 3 - f, 0]), angle=PI / 6, color=WHITE))
            mais1esq = Text(text="+1", font_size=15).move_to((-3, 2.8 - f, 0))
            mais1dir = Text(text="+1", font_size=15).move_to((3, 2.8 - f, 0))
            self.add(mais1dir)
            self.play(ShowCreation(flecha))
            self.add(mais1esq)
            self.wait(0.2)

        self.wait(4)

    def outro_inversa(self):
        texto = Text("Por meio das funções bijetivas, foi possível criar as ideias de \n"
                     "números como a conhecemos, permitindo uma revolução na maneira\n"
                     "de se interagir com o mundo tangível.",
                     font_size=30).move_to((0, 1, 0))

        self.play(Write(texto))

        self.wait(8)

    def construct(self) -> None:
        self.intro()
        self.clear()
        self.bijecao_ovelhas_pedras()
        self.clear()
        self.intro_inversa()
        self.clear()
        self.inversa()
        self.clear()
        self.outro_inversa()


