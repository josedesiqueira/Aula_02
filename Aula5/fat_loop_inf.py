from manim import *

class FatorialLoop(MovingCameraScene):
    def construct(self):
        # Texto fixo no topo: regras do fatorial, alinhadas à esquerda
        regra1 = MathTex("Fat(n) = n \cdot Fat(n-1)", font_size=50).to_edge(UP).to_edge(LEFT)
        regra2 = MathTex("Fat(0) = 1", font_size=50).next_to(regra1, DOWN).to_edge(LEFT)
        self.play(Write(regra1), Write(regra2))  # Usar Write para os textos

        # Início da recursão para n = -1
        n = -1
        posicao = LEFT * 3  # Posição inicial abaixo das regras

        # Cria as chamadas recursivas uma por uma, usando Write, e câmera descendo cada vez mais rápido
        textos = []
        for i in range(50):  # Limitar a 20 para evitar loop infinito na animação
            texto_chamada = MathTex(f"Fat({n})",  "=",  f"{n}", "\cdot", f"Fat({n-1})",
                                    font_size=40).move_to(posicao)
            textos.append(texto_chamada)
            if i > 2:
                self.play(Write(texto_chamada), self.camera.frame.animate.move_to(textos[i - 1]),   #self.camera.frame.animate.shift(DOWN * 0.5 + RIGHT * 1.5),
                          run_time=(1 - (i - 2) * 0.02 if 1 - (i - 2) * 0.02 > 0 else 0.15))  # Câmera descendo, acelerando
            else:
                self.play(Write(texto_chamada), run_time=(1 - i * 0.02 if 1 - i * 0.02 > 0 else 0.15))
            n -= 1
            posicao = texto_chamada[4].get_center() + DOWN * 0.5 + RIGHT * 1.45
            #posicao += RIGHT * 2.525 + DOWN * 0.5  # Movimento diagonal

        self.wait(2)
