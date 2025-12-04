from manim import *
import numpy as np
import random

# --- CONFIGURATION ---
# Change these values to alter the scene's dimensions
SCENE_WIDTH = 14.22  # MUnits
SCENE_HEIGHT = 8  # MUnits
GRID_STEP = 0.5  # The spacing for the finer grid lines and labels


# --- This helper function creates the "shake" effect. ---
def get_shake_animation(mobject, max_shake_distance=0.05, num_shakes=10):
    """
    Creates a sequence of rapid movements for a shake effect.
    Uses Succession to ensure animations play one after another.
    """
    start_pos = mobject.get_center()
    shake_positions = []
    for _ in range(num_shakes):
        dx = random.uniform(-max_shake_distance, max_shake_distance)
        dy = random.uniform(-max_shake_distance, max_shake_distance)
        shake_positions.append(start_pos + np.array([dx, dy, 0]))

    animations = []
    for pos in shake_positions:
        # Use .animate.move_to() instead of ApplyMethod
        animations.append(mobject.animate.move_to(pos).build())

    animations.append(mobject.animate.move_to(start_pos).build())
    animations.append(FadeOut(mobject))
    return Succession(*animations, run_time=0.3, lag_ratio=1)


class Divisao_Definicao(Scene):
    """
    An animation demonstrating recursive addition (`divisao`).

    """

    def construct(self):
        
        self.intro()

        # 1. Set up the definitions on the left side of the screen
        definitions = self.create_definitions_display()
        self.play(Write(definitions))
        self.wait(1)

        # 2. Run the main animation for the calculation
        self.animate_recursive_steps(definitions)
        self.wait(3)

    def intro(self):

    # 1) Multiplicando dois números" aparece no centro da tela
        titulo = Text("Divisão de dois números", font_size=40)
        self.play(Write(titulo))
        self.wait(1)

        # 2) O texto se move para o topo e para a extremidade esquerda da tela
        self.play(titulo.animate.to_edge(UP).to_edge(LEFT))
        self.wait(1)

        sublinhado = Underline(titulo, color = YELLOW)
        self.play(Create(sublinhado))

        # 3) Abaixo do título, aparece a definição, alinhada à esquerda
        definicao1 = Text(
            "Considere dois números naturais A e B",
            font_size=22
        )
        self.play(Write(definicao1.next_to(titulo, DOWN, buff=0.5).align_to(titulo, LEFT)))
        self.wait(1)

        definicao = Text(
            "Dividir A por B significa contar quantas vezes podemos subtrair B de A obtendo um \nresultado maior ou igual a zero",
            font_size=22
        )
        self.play(Write(definicao.next_to(definicao1, DOWN, buff=0.5).align_to(titulo, LEFT)))
        self.wait(1)

        # 4) Abaixo, aparece "Exemplo:", alinhado à esquerda
        exemplo_titulo = Text("Exemplo", font_size=26)
        self.play(Write(exemplo_titulo.next_to(definicao, DOWN, buff=0.5).align_to(definicao, LEFT)))
        self.wait(1)

        sublinhado = Underline(exemplo_titulo, color = RED)
        self.play(Create(sublinhado))

        frase = Text("Sabemos que dividir 7 por 2 significa contar quantas vezes podemos subtrair 2 de 7:", font_size=22).next_to(exemplo_titulo, DOWN, buff=0.3).align_to(exemplo_titulo, LEFT)
        self.play(Write(frase))
        self.wait(1)

        

        # 5) A animação do exemplo "4 * 3 = ..."

        ex11 = Text("7 / 2", font_size=20).next_to(frase, DOWN, buff=0.8).align_to(frase, LEFT)
        self.play(Write(ex11), runtime = 2)

        ex12 = Text("= 1 + 5 / 2", font_size=20).next_to(ex11, RIGHT, buff=0.2)
        self.play(Write(ex12), runtime = 2)

        ex13 = Text("= 1 + 1 + 1 + 0 = 3", font_size=20).next_to(ex11, RIGHT, buff=0.2)

        ex1 = VGroup(ex11, ex12)
        self.wait(2)


        

        ex21 = Text("5 / 2", font_size=20).move_to(np.array([-4.45, -1.8, 0]))
        self.play(Write(ex21), runtime = 2)

        ex22 = Text("= 1 + 3 / 2", font_size=20).next_to(ex21, RIGHT, buff=0.2)
        self.play(Write(ex22), runtime = 2)

        ex23 = Text("= 1 + 1 + 0", font_size=20).next_to(ex21, RIGHT, buff=0.2)

        self.wait(2)




        ex31 = Text("3 / 2", font_size=20).move_to(np.array([-2.65, -2.4, 0]))
        self.play(Write(ex31), runtime = 2)

        ex32 = Text("= 1 + 1 / 2", font_size=20).next_to(ex31, RIGHT, buff=0.2)
        self.play(Write(ex32), runtime = 2)

        ex33 = Text("= 1 + 0", font_size=20).next_to(ex31, RIGHT, buff=0.2)

        self.wait(2)



        ex41 = Text("1 / 2 = 0", font_size=20).move_to(np.array([-0.5, -3, 0]))
        self.play(Write(ex41), runtime = 2)

        ex42 = Text("resto = 1", font_size=20).next_to(ex41, RIGHT, buff=1.2)

        seta = Arrow(
            start=ex41,
            end=ex42,
            color=RED
        )

        self.play(GrowArrow(seta))

        self.play(Write(ex42), runtime = 2)


        self.wait(2)

        ex4 = VGroup(ex42, seta)


        self.remove(ex32)
        self.play(Transform(ex41, ex33), runtime=2)
        self.play(ex4.animate.next_to(ex41, RIGHT, buff=0.5))

        ex3 = VGroup(ex31, ex41)

        self.wait(2.5)

        self.remove(ex22)
        self.play(Transform(ex3, ex23), runtime=2)
        self.play(ex4.animate.next_to(ex3, RIGHT, buff=0.5))

        ex2 = VGroup(ex21, ex3)

        self.wait(2.5)

        self.remove(ex12)
        self.play(Transform(ex2, ex13), runtime=2)
        self.play(ex4.animate.next_to(ex2, RIGHT, buff=0.5))

        self.wait(2.5)

        ret = VGroup(ex2, ex11)

        retangulo_vermelho = SurroundingRectangle(ret, color=RED, buff=0.2)
        
        # 3. Anime a criação do retângulo
        self.play(Create(retangulo_vermelho))
        self.wait(2)

    
    
        # 6) Generalização com A e B, alinhada à esquerda
        generalizacao = Text(
            "Trocando 7 por A e 2 por B podemos generalizar a divisão de dois números...",
            font_size=24, line_spacing=1.5).next_to(ex2, DOWN, buff=1.0).align_to(ex11, LEFT)
        self.play(Write(generalizacao))
        self.wait(3)

        

        self.clear()


    def create_definitions_display(self):
        """Creates and arranges the definition texts for div."""
        # Font size for the definitions reduced for a better fit


        def2 =  Text("(1)   div(A, B) = 0", font_size=25)

        cond2 = Text("se A < B e B ≠ 0", font_size=25).next_to(def2, RIGHT, buff=4)

        def3 = Text("(2)   div(A, B) = 1 + div(A - B, B)", font_size=25)


        # Alinha def3 abaixo de def2, mantendo a borda esquerda alinhada
        def3.next_to(def2, DOWN, aligned_edge=LEFT, buff=0.8)

        cond3 = Text("se A >= B e B ≠ 0", font_size=25).next_to(def3, RIGHT, buff=1.5)


        # Agrupa todos os objetos em um único VGroup, mantendo o acesso por índice
        definitions_group = VGroup(def2, cond2, def3, cond3)

        # Posiciona o grupo final
        definitions_group.to_edge(UP + LEFT, buff=0.4)

        return definitions_group

    def animate_recursive_steps(self, definitions):
        """Animates the evaluation of mult(4, 3) on a single line."""
        a, b = 7, 2
        
        # Reduced font size for the main expression line to prevent overflow
        main_font_size = 28

        calculation_line = VGroup()

        # Create the initial expression with the desired format
        texto = Text("Calculando...", font_size = 20)
        texto.align_to(definitions, LEFT)
        texto.to_edge(DOWN, buff = 2.5)
        self.play(Write(texto))
        self.wait(1)

        current_expression = Text(f"div({a}, {b})", font_size=18)

        # Position the first element correctly.
        current_expression.align_to(definitions, LEFT)
        current_expression.to_edge(DOWN, buff=1.5)

        calculation_line.add(current_expression)
        self.play(Write(current_expression))
        self.wait(1)

        ite = 0
        dist = 0

        while a >= b:

            probe = current_expression.copy()
            probe.scale(30 / main_font_size)

            # --- Probing animations ---
            # Use .animate.move_to()
            self.play(probe.animate.move_to(RIGHT * 5.0 + UP))
            self.play(probe.animate.align_to(definitions[0], UP))

            # get_part_by_text does not work with Text in Manim CE.
            # You can get the part by finding the index or by creating it separately.
            # Here we are just using a simple SurroundingRectangle, which is a better approach.
            box_def = SurroundingRectangle(definitions[1][2:5], color=RED)
            box_probe = SurroundingRectangle(probe[4:-1], color=RED)
            
            self.play(Create(box_def), Create(box_probe))
            # The get_shake_animation is already adapted to CE
            self.play(get_shake_animation(box_probe.copy()))
            self.play(FadeOut(box_def), FadeOut(box_probe))

            self.play(probe.animate.align_to(definitions[2], UP))

            # --- Rule 3 Success ---
            success_box = SurroundingRectangle(definitions[3][2:6], color=YELLOW, buff=0.1)
            box_probe = SurroundingRectangle(probe[4:-1], color=YELLOW)
            self.play(Create(success_box),Create(box_probe))
            self.wait(0.5)

            self.play(FadeOut(success_box), FadeOut(box_probe))

            success_box = SurroundingRectangle(definitions[3][7:], color=YELLOW, buff=0.1)
            box_probe = SurroundingRectangle(probe[6], color=YELLOW)
            self.play(Create(success_box),Create(box_probe))
            self.wait(0.5)

            self.play(FadeOut(success_box), FadeOut(box_probe))

            success_box = SurroundingRectangle(definitions[2][3:], color=YELLOW, buff=0.1)
            self.play(Create(success_box))
            self.wait(0.5)

            # Adjusted intermediate text font size
            intermediate_text = f"div({a}, {b}) = 1 + div({a - b}, {b})"
            intermediate_expr = Text(intermediate_text, font_size=25)

            
            # Aligning to the center of the definition's text
            intermediate_expr.move_to(np.array([-3.8, 1.5, 0]))
            self.play(Transform(probe, intermediate_expr))
            #self.play(Write(intermediate_expr))
            self.wait(1)


            # --- Add the next part of the equation to the line ---
            equals_sign = Text("=", font_size=18).next_to(current_expression, RIGHT, buff=0.3)
            rule_num = Text("(2)", font_size=18).next_to(equals_sign, UP, buff=0.15)
            self.play(Write(equals_sign), Write(rule_num))

            # Update values
            a = a-b
            ite += 1

            next_expression = self.create_sub_expression(a, b, ite, 12).next_to(equals_sign, RIGHT, buff=0.2)

            # Fade out the highlights
            self.play(FadeOut(success_box))

            # Transform the intermediate step into the final result
            self.play(Transform(probe, next_expression))
            self.remove(probe)
            self.add(next_expression)

            calculation_line.add(equals_sign, rule_num, next_expression)
            next_expression = self.create_sub_expression(a, b, 0, 12).next_to(equals_sign, RIGHT, buff=0.8 + dist)
            current_expression = next_expression
            self.wait(1)

            dist += 0.5

        # --- Base Case Step ---
        probe = current_expression.copy()
        probe.scale(30 / main_font_size)

        self.play(probe.animate.move_to(RIGHT * 5.0 + UP))
    
        self.play(probe.animate.align_to(definitions[0], UP))
        success_box = SurroundingRectangle(definitions[1][2:5], color=YELLOW, buff=0.1)
        box_probe = SurroundingRectangle(probe[4:-1], color=YELLOW)
        self.play(Create(success_box),Create(box_probe))
        self.wait(0.5)

        self.play(FadeOut(success_box), FadeOut(box_probe))

        success_box = SurroundingRectangle(definitions[1][6:], color=YELLOW, buff=0.1)
        box_probe = SurroundingRectangle(probe[6], color=YELLOW)
        self.play(Create(success_box),Create(box_probe))
        self.wait(0.5)

        self.play(FadeOut(success_box), FadeOut(box_probe))

        success_box = SurroundingRectangle(definitions[0][3:], color=YELLOW, buff=0.1)
        self.play(Create(success_box))
        self.wait(0.5)

        # Adjusted intermediate text font size
        intermediate_text = f"  div({a}, {b}) = 0"
        intermediate_expr = Text(intermediate_text, font_size=25)

        # Aligning to the center of the definition's text
        intermediate_expr.move_to(np.array([-4.8, 2.9, 0]))
        self.play(Transform(probe, intermediate_expr))
        self.wait(1)


        # --- Add the final result to the line ---
        equals_sign = Text("=", font_size=18).next_to(current_expression, RIGHT, buff=0.3)
        rule_num = Text("(1)", font_size=18).next_to(equals_sign, UP, buff=0.15)


        self.play(Write(equals_sign), Write(rule_num))
        self.wait(1)

        self.play(FadeOut(success_box))

        expressao_final = Text(f'1 + 1 + 1 + 0 = 3', font_size=18).next_to(equals_sign, RIGHT, buff=0.2)
        self.play(Transform(probe, expressao_final))
        self.remove(probe)
        self.add(expressao_final)
           

        self.wait(1)


        calculation_line.add(equals_sign, rule_num, expressao_final)
        final_box = SurroundingRectangle(calculation_line, color=GREEN, buff=0.2)
        self.play(Create(final_box))

    def create_sub_expression(self, a, b, ite, font_size=18):
        """
        Creates a single Text mobject for expressions like "a + mult(a, b)"
        to ensure consistent font sizing.
        """
        string = f'1 + '*ite

        expression = Text(f"{string} div({a}, {b})", font_size=18)
        return expression
