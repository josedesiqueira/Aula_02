from manim import *
import numpy as np

class Crivo(MovingCameraScene):

    def grid(self):
        dots = dict()
        var_index = 0

        for x in range(-7, 8):
            for y in range(-4, 5):
                dots[f"{var_index}"] = Dot(np.array([x, y, 0]), radius=0.02)
                var_index = var_index + 1

        for dot in  dots.values():
            self.add(dot)

        """
        O centro da Tela no Manim é o (0, 0).
        Oficialmente, a tela é um quadriculado de 14x8, mas podemos usar como referêncaia 15x9 para aproveitarmos a
        a simetria dos ímpares. Vamos usar isso para montar nosso crivo.
        """

    def tabela_numeros(self):
        """
        Essa função gerará a tabela de números para o crivo.
        Como serão 10 linhas, a quinta será centrada no (0,0), elas serão construídas de cima para baixo.

        :return:
        """

        self.numeros = dict()
        spacing = 1.5  # Adjust this value to control horizontal spacing

        for i in range(1, 101, 10):

            start_x = -4.5 * spacing  # 9 gaps (10 numbers) * spacing / 2
            for j in range(i, i + 10):

                col = j - i  # Column index (0 to 9)
                x_pos = start_x + col * spacing  # Position with spacing
                row_number = (i - 1) // 10  # Correct row index (0 for 1-10, 1 for 11-20, etc.)
                y_pos = 4 - row_number * 1  # Start at y=4, decrease by 1.8 units per row

                self.numeros[j] = Text(f"{j}", font_size = 40).move_to((x_pos, y_pos, 0))
                self.add(self.numeros[j])

        self.remove(self.numeros[1])

    def gera_multiplos(self, n: int):
        multiplos = []
        for i in range(n, n * (100 // n) + n, n):
            multiplos.append(i)
        return multiplos

    def crivo(self):

        ns = [i for i in range(2, 101)]

        multiplos_dos_primos = dict()
        primos = [2, 3, 5, 7]
        primos_gerados = []
        for i, n in enumerate(primos):
            # Para facilitar o código, vamos os múltiplos de p se ele for um múltiplo do primo anterior, sendo p primo.
            # Precisamos fazer isso justamente para verificar na diferença de altura de y na hora de mover a câmera,
            # pois o multiplo anterior já pode ter ocorrido.
            multiplos = self.gera_multiplos(n)[1:]

            if n > 2:
                for primo_gerado in primos_gerados:  # Precisamos verificar se já repetiu em todos os primos anteriores
                    for multiplo in multiplos:
                        if multiplo in multiplos_dos_primos[primo_gerado]:
                            multiplos.remove(multiplo)
                primos_gerados.append(n)
                multiplos_dos_primos[n] = multiplos
            else:
                multiplos_dos_primos[2] = multiplos
                primos_gerados.append(2)

        self.linhas = dict()
        for i in range(1, 11):

            group = VGroup(*[self.numeros[i] for i in range(10 * (i - 1) + 1, 10 * i + 1)])
            self.linhas[i] = group

        for primo in multiplos_dos_primos:

            circle = Circle(color=YELLOW, radius=self.linhas[1].height / 2 + 0.2).move_to(self.numeros[primo])
            self.play(FadeIn(circle), run_time=0.30)

            animacoes = dict()
            grupos = dict()
            for i, multiplo in enumerate(multiplos_dos_primos[primo]):

                if multiplo in ns:
                    #print('p', primo)
                    if self.numeros[multiplos_dos_primos[primo][i - 1]].get_y() > self.numeros[multiplos_dos_primos[primo][i]].get_y():
                        # Verica se houve mudança de linha. Se sim, executa as animações
                        # da linha anterior e depois muda de linha.
                        # A verificação sempre tem que ser pelos índices e nunca pelos múltiplos, justamente pela filtragem...

                        try:
                            self.add(*[animacao for animacao in
                                      animacoes.values()])
                            #self.remove(*[grupo for grupo in grupos.values()])
                        except ValueError:
                            pass

                        self.play(
                            self.camera.frame.animate
                            .set(width=self.linhas[multiplo // 11 + 1].width * 1.1)
                            .move_to(self.linhas[multiplo // 11 + 1]),
                            run_time=1)
                        self.wait(1)

                        animacoes = dict()
                        grupos = dict()

                    animacoes[multiplo] = self.numeros[multiplo].set_color(RED).set_opacity(0.3)
                    ns.remove(multiplo)

                if multiplo == multiplos_dos_primos[primo][-1] and self.numeros[multiplo].get_y() == -5:
                    # -5 é a coordenada y da última linha
                    # Precisamos verificar se é o último elemento na última linha.

                    if animacoes != {}:
                        self.play(
                            self.camera.frame.animate
                            .set(width=self.linhas[multiplo // 11 + 1].width * 1.1)
                            .move_to(self.linhas[multiplo // 11 + 1]),
                            run_time=1)
                        self.wait(1)

                    try:
                        self.add(*[animacao for animacao in
                                      animacoes.values()])
                        #self.remove(*[grupo for grupo in grupos.values()])
                    except ValueError:
                        pass

                    animacoes = dict()

            self.play(Restore(self.camera.frame))
            self.wait(0.5)
            self.play(FadeOut(circle, run_time=0.30))
            self.remove(circle)

        for primo in ns:
            circle = Circle(color=YELLOW, radius=self.linhas[1].height / 2 + 0.2).move_to(self.numeros[primo])
            self.play(FadeIn(circle), run_time=0.30)


    def apaga_nao_primos(self):
        tudo_na_tela = self.mobjects
        nao_primos = [elemento for elemento in tudo_na_tela
                    if isinstance(elemento, Text) and elemento.get_color() == RED]
        self.play(FadeOut(*nao_primos))
        self.remove(*nao_primos)


    def construct(self):
        #self.grid()
        self.camera.frame.move_to((0, -0.5, 0))
        self.play(self.camera.frame.animate.scale(1.4))
        self.camera.frame.save_state()
        self.tabela_numeros()
        self.wait(2)
        self.crivo()
        self.play(Restore(self.camera.frame))
        self.wait(1)
        self.apaga_nao_primos()
        self.wait(3)
