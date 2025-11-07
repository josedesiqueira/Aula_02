from manim import *

class FatorialLoop(MovingCameraScene):
    def construct(self):
        # Texto fixo no topo: regras do fatorial, alinhadas à esquerda
        regra1 = Text("Fat(n) = n * Fat(n-1)", font_size=36).to_edge(UP).to_edge(LEFT)
        regra2 = Text("Fat(0) = 1", font_size=36).next_to(regra1, DOWN).to_edge(LEFT)
        self.play(Write(regra1), Write(regra2))  # Usar Write para os textos

        # Início da recursão para n = -1
        n = -1
        posicao = ORIGIN + DOWN * 2  # Posição inicial abaixo das regras

        # Cria as chamadas recursivas uma por uma, usando Write, e câmera descendo cada vez mais rápido
        for i in range(50):  # Limitar a 20 para evitar loop infinito na animação
            texto_chamada = Text(f"Fat({n}) = {n} * fat({n-1})", font_size=24).move_to(posicao)
            self.play(Write(texto_chamada), self.camera.frame.animate.shift(DOWN * 0.5 + RIGHT * 0.5), run_time=(1 - i * 0.05 if 1 - i * 0.05 > 0 else 0.15))  # Câmera descendo, acelerando
            n -= 1
            posicao += RIGHT * 1 + DOWN * 0.5  # Movimento diagonal

        self.wait(2)