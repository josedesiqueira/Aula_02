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
        
        # Gerar linhas
        self.linhas = dict()
        for i in range(1, 11):
            group = VGroup(*[self.numeros[i] for i in range(10 * (i - 1) + 1, 10 * i + 1)])
            self.linhas[i] = group

    def gera_multiplos(self, n: int):
        multiplos = []
        for i in range(n, n * (100 // n) + n, n):
            multiplos.append(i)
        return multiplos
    
    def gera_dicionario_multiplos(self, keys):
        """
         Retorna dicionário {Primo: Multiplos} sem repetir valores.
        """
        
        output_dict = dict()
        conferidos = set()
        for n in keys:
            multiplos = self.gera_multiplos(n)[1:]
            novos_primos = [m for m in multiplos if m not in conferidos]
            output_dict[n] = novos_primos
            
            conferidos.update(novos_primos)
        return output_dict
    
    def focar_numero(self, numero):
        circle = Circle(color=YELLOW, radius=self.linhas[1].height / 2 + 0.2).move_to(self.numeros[numero])
        self.play(FadeIn(circle), run_time=0.30)
        
#        self.focus = Arrow(
#            start=self.numeros[numero].get_center() + UP*1,
#            end=self.numeros[numero].get_center() + UP*0.5,
#            buff=0,
#            color=YELLOW
#        ).scale(1.5)
#        self.play(GrowArrow(self.focus), run_time=0.3)

    def crivo(self):

        ns = [i for i in range(2, 101)]

        primos = [2, 3, 5, 7]
        multiplos_dos_primos = self.gera_dicionario_multiplos(primos) # {Primo: Multiplos} sem redundância
        
        for primo in multiplos_dos_primos:
            self.focar_numero(primo)
            
            for i, multiplo in enumerate(multiplos_dos_primos[primo]):
                if multiplo not in ns:
                    continue
                
                num = self.numeros[multiplo]
                
                if i < 3:
                    self.play(
                        self.camera.frame.animate
                        .set(width=self.linhas[multiplo // 11 + 1].width * 1.1)
                        .move_to(self.linhas[multiplo // 11 + 1]),
                           run_time=1)
                    
                    circle = Circle(color=RED, radius=self.linhas[1].height / 2 + 0.2).move_to(num)
                    self.play(FadeIn(circle), run_time = 0.30)
                    self.play(FadeOut(circle), runtime = 0.5)
                    
                    self.play(
                        num.animate.set_color(RED).set_opacity(0.5),
                        run_time = 0.25)
                    
                    ns.remove(multiplo)
                    
                    if i == 2:
                        self.play(Restore(self.camera.frame))
                        
                    continue
                       
                self.play(
                    num.animate.set_color(RED).set_opacity(0.5),
                    run_time=0.2)
                ns.remove(multiplo)

    def apaga_nao_primos(self):
        tudo_na_tela = self.mobjects
        nao_primos = [elemento for elemento in tudo_na_tela
                    if isinstance(elemento, Text) and elemento.get_color() == RED]
        self.play(*[FadeOut(composto) for composto in nao_primos], run_time=0.5)
        self.remove(*nao_primos)
        
    def alinha_primos(self):
        primos_restantes = [
            elemento for elemento in self.mobjects
            if isinstance(elemento, Text)
        ]

        spacing = 1.0  
        total = len(primos_restantes)
        start_x = - (total - 1) / 2 * spacing 

        animations = []
        for idx, num in enumerate(primos_restantes):
            row = idx // 15
            col = idx % 15

            total_in_row = min(15, len(primos_restantes) - row * 15)
            start_x = - (total_in_row - 1) / 2 * spacing  # centraliza

            target_pos = np.array([start_x + col * spacing, 2 - row * 1.2, 0])
            animations.append(num.animate.move_to(target_pos))

        self.play(*animations, run_time=2)
        
    def remove_highlights(self):
        highlights = [
            elemento for elemento in self.mobjects
            if isinstance(elemento, VMobject) and not isinstance(elemento, Text)
        ]
        self.play(*[FadeOut(h) for h in highlights], run_time=0.5)
        self.remove(*highlights)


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
        self.remove_highlights()
        self.wait(1)
        self.alinha_primos()
        self.wait(3)
