from manimlib import *
from numpy import array

class Bijecao(Scene):
    def construct(self):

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
            self.wait(0.5)

        self.wait(2)

        definicao = Text("Conforme as ovelhas chegam, adicionamos uma pedra para representá-la.\nPortanto, a quantidade de pedras deve ser igual à de ovelhas e vice-versa.",
                         font_size=24).to_edge(DOWN)
        self.add(definicao)

        self.wait(3)
