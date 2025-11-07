from manim import *

class FatorialLoop(MovingCameraScene):
    def construct(self):
        # Texto fixo no topo: regras do fatorial, alinhadas à esquerda
        regra1 = MathTex("fat(n) = n \cdot fat(n-1)", font_size=50).to_edge(UP).to_edge(LEFT)
        regra2 = MathTex("fat(0) = 1", font_size=50).next_to(regra1, DOWN).to_edge(LEFT)
        self.play(Write(regra1), Write(regra2))  # Usar Write para os textos

        # Início da recursão para n = -1
        n = -1
        posicao = LEFT * 3  # Posição inicial abaixo das regras

        # Cria as chamadas recursivas uma por uma, usando Write, e câmera descendo cada vez mais rápido
        textos = []
        for i in range(20):  # Limitar a 20 para evitar loop infinito na animação
            texto_chamada = MathTex(f"fat({n})",  "=",  f"{n}", "\cdot", f"fat({n-1})",
                                    font_size=40).move_to(posicao)
            textos.append(texto_chamada)
            if i > 2:
                self.play(Write(texto_chamada), self.camera.frame.animate.move_to(textos[i - 1]),
                          run_time=(1 - (i - 2) * 0.08 if 1 - (i - 2) * 0.08 > 0 else 0.15))  # Câmera descendo, acelerando
            else:
                self.play(Write(texto_chamada), run_time=(1 - i * 0.02 if 1 - i * 0.02 > 0 else 0.15))
            n -= 1
            posicao = texto_chamada[4].get_center() + DOWN * 0.5 + RIGHT * 1.45
            #posicao += RIGHT * 2.525 + DOWN * 0.5  # Movimento diagonal


        self.wait(2)
