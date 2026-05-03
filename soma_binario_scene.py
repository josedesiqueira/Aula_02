from manim import *


class SomaBinaria(Scene):
    def construct(self):
        # Configuração da cena com fundo preto
        self.camera.background_color = BLACK

        # Título
        titulo = Text("Somando dois números binários", font_size=48, color=WHITE)
        titulo.to_edge(UP, buff=0.5)
        self.play(Write(titulo))

        # Criar tabela de operações com linhas divisórias
        table = Table(
            [["a: 0 + 0 = 0", "b: 0 + 1 = 1", "c: 1 + 0 = 1", "d: 1 + 1 = 0, vai 1"],
             ["e: 1 + 0 + 0 = 1", "f: 1 + 0 + 1 = 0, vai 1", "g: 1 + 1 + 0 = 0, vai 1",
              "h: 1 + 1 + 1 = 1, vai 1"]],
            row_labels=None,
            col_labels=None,
            include_outer_lines=True,
            line_config={"color": WHITE},
            v_buff=0.6,
            h_buff=0.8
        ).scale(0.45)

        thin = {"stroke_width": 1.2}
        table.set_style(**thin)
        table.get_vertical_lines().set_style(**thin)
        table.get_horizontal_lines().set_style(**thin)

        # Colorir os textos da tabela
        for i in range(2):
            for j in range(4):
                cell = table.get_entries((i + 1, j + 1))
                cell.set_color(WHITE)
                cell.scale(0.75)

        table.next_to(titulo, DOWN, buff=0.5)

        self.play(Create(table))

        # Subtítulo "Exemplo:"
        exemplo = Text("Exemplo:", font_size=36, color=YELLOW)
        exemplo.next_to(table, DOWN, buff=0.8)
        exemplo.to_edge(LEFT, buff=2)

        # Números binários para somar
        primeiro_numero = "101101011000"
        segundo_numero = "110001111101"

        # Preparando a exibição da soma
        primeiro_digitos = VGroup(
            *[Text(digit, color=WHITE, font_size=24, font="Monospace") for digit in primeiro_numero])
        primeiro_digitos.arrange(RIGHT, buff=0.4)
        primeiro_digitos.move_to(ORIGIN)

        segundo_digitos = VGroup(
            *[Text(digit, color=WHITE, font_size=24, font="Monospace") for digit in segundo_numero])
        segundo_digitos.arrange(RIGHT, buff=0.4)
        segundo_digitos.next_to(primeiro_digitos, DOWN, buff=0.3, aligned_edge=LEFT)

        # Linha vertical e labels x, y, x+y
        v_line = Line(
            (0, -1, 0),
            (0, -3, 0),
            color=WHITE
        )
        v_line.next_to(primeiro_digitos, RIGHT, buff=0.7).move_to(v_line.get_center() + DOWN * 0.75)

        x_label = Text("x", color=WHITE, font_size=24).next_to(v_line, RIGHT, buff=0.3)
        x_label.align_to(primeiro_digitos, UP)

        y_label = Text("y", color=WHITE, font_size=24).next_to(v_line, RIGHT, buff=0.3)
        y_label.align_to(segundo_digitos, UP)

        # Símbolo de soma
        plus_sign = Text("+", color=WHITE, font_size=24).next_to(segundo_digitos, LEFT, buff=0.3)

        # Linha horizontal
        line = Line(
            v_line.get_bottom() - LEFT * 8,
            v_line.get_bottom() + RIGHT * 0.5,
            color=WHITE
        )
        line.next_to(segundo_digitos, DOWN, buff=0.3)

        # Posicionar x+y abaixo da linha horizontal e alinhado com v_line
        plus_label = Text("x + y", color=WHITE, font_size=24)
        plus_label.next_to(v_line, RIGHT, buff=0.3)
        plus_label.next_to(y_label, DOWN, buff=0.5)
        plus_label.align_to(y_label, LEFT)

        # Exibir números, símbolo, linhas e labels
        self.play(
            FadeIn(primeiro_digitos),
            FadeIn(segundo_digitos),
            Write(plus_sign),
            Create(line),
            Create(v_line),
            Write(x_label),
            Write(y_label),
            Write(plus_label)
        )

        # Preparar para a soma
        resultado = []
        vai_um = 0
        operacoes = []

        # Realizar a soma de trás para frente
        for i in range(len(primeiro_numero) - 1, -1, -1):
            a = int(primeiro_numero[i])
            b = int(segundo_numero[i])

            if vai_um == 0:
                if a == 0 and b == 0:
                    soma, operacao, vai_um = 0, 'a', 0
                elif (a == 0 and b == 1):
                    soma, operacao, vai_um = 1, 'b', 0
                elif (a == 1 and b == 0):
                    soma, operacao, vai_um = 1, 'c', 0
                else:  # 1 + 1
                    soma, operacao, vai_um = 0, 'd', 1
            else:  # com vai um
                if a == 0 and b == 0:
                    soma, operacao, vai_um = 1, 'e', 0
                elif (a == 0 and b == 1):
                    soma, operacao, vai_um = 0, 'f', 1
                elif (a == 1 and b == 0):
                    soma, operacao, vai_um = 0, 'g', 1
                else:  # 1 + 1 + 1
                    soma, operacao, vai_um = 1, 'h', 1

            resultado.insert(0, str(soma))
            operacoes.insert(0, operacao)

        # Criar os dígitos do resultado e letras das operações
        resultado_digitos = VGroup(*[Text(digit, color=GREEN, font_size=24, font="Monospace") for digit in resultado])
        resultado_digitos.arrange(RIGHT, buff=0.4)
        resultado_digitos.next_to(line, DOWN, buff=0.3)
        resultado_digitos.align_to(segundo_digitos, LEFT)

        operacoes_texto = VGroup(*[Text(op, color=YELLOW, font_size=18, font="Monospace") for op in operacoes])

        for i in range(len(operacoes_texto)):
            operacoes_texto[i].next_to(resultado_digitos[i], DOWN, buff=0.3)

        operacoes_texto.align_to(operacoes_texto[0], DOWN)

        # Animação da soma passo a passo
        carry_text = None
        for i in range(len(primeiro_numero)):
            idx = len(primeiro_numero) - 1 - i
            primeiro_destaque = primeiro_digitos[idx].copy().set_color(YELLOW)
            segundo_destaque = segundo_digitos[idx].copy().set_color(YELLOW)
            operacao = operacoes[idx]
            row_idx = 0 if operacao in 'abcd' else 1
            col_idx = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 0, 'f': 1, 'g': 2, 'h': 3}[operacao]
            cell = table.get_entries((row_idx + 1, col_idx + 1))
            cell_highlight = cell.copy().set_color(YELLOW)

            animation_group = [FadeIn(primeiro_destaque), FadeIn(segundo_destaque)]
            if carry_text:
                self.remove(carry_text)
                carry_text = None
            self.play(*animation_group)
            self.play(Transform(cell, cell_highlight), run_time=0.5)

            resultado_atual = resultado_digitos[idx].copy()
            operacao_atual = operacoes_texto[idx].copy()
            self.play(FadeIn(resultado_atual))
            self.play(FadeIn(operacao_atual))
            self.play(cell.animate.set_color(WHITE), run_time=0.5)

            if operacao in 'dfgh' and idx > 0:
                carry_text = Text("1", color=RED, font_size=28, font="Monospace")
                carry_text.next_to(primeiro_digitos[idx - 1], UP, buff=0.1)
                self.play(FadeIn(carry_text))
                self.wait(0.5)
            self.remove(primeiro_destaque, segundo_destaque)
            self.wait(0.5)

        # --- START: Final Carry Animation (Appear on top, then move down) ---

        # The final group for the rectangle starts with just the 12-bit result
        final_result_group = VGroup(resultado_digitos)

        if vai_um == 1:
            # 1. Create the red carry text and make it appear on top
            final_carry_top = Text("1", color=YELLOW, font_size=28, font="Monospace")
            final_carry_top.next_to(primeiro_digitos[0], UP + LEFT, buff=0.3)
            self.play(Write(final_carry_top))
            self.wait(0.5)

            # 2. Create the green result digit (the target for the animation)
            final_carry_bottom = Text("1", color=GREEN, font_size=24, font="Monospace")
            final_carry_bottom.next_to(resultado_digitos, LEFT, buff=0.4)

            # 3. Animate the transformation from the top position to the bottom
            self.play(Transform(final_carry_top, final_carry_bottom))
            self.wait(0.5)

            # 4. The transformed text is now the 13th bit, add it to the group
            final_result_group = VGroup(final_carry_top, resultado_digitos)

        # --- END: Final Carry Animation ---

        # Mostrar o resultado final com retângulo amarelo
        resultado_rect = SurroundingRectangle(final_result_group, color=YELLOW, buff=0.2)
        self.play(Create(resultado_rect))
        self.wait(2)