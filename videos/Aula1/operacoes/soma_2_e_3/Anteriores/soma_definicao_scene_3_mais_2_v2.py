from manim import *
import numpy as np
import random


def get_shake_animation(mobject, max_shake_distance=0.05, num_shakes=10):
    start_pos = mobject.get_center()
    shake_positions = []
    for _ in range(num_shakes):
        dx = random.uniform(-max_shake_distance, max_shake_distance)
        dy = random.uniform(-max_shake_distance, max_shake_distance)
        shake_positions.append(start_pos + np.array([dx, dy, 0]))

    animations = []
    for pos in shake_positions:
        # Alteração: ApplyMethod(mobject.move_to, pos) -> mobject.animate.move_to(pos)
        animations.append(mobject.animate.move_to(pos))

    # Alteração: ApplyMethod(mobject.move_to, start_pos) -> mobject.animate.move_to(start_pos)
    animations.append(mobject.animate.move_to(start_pos))
    animations.append(FadeOut(mobject))

    # Alteração: Removido run_time=0.3 de Succession.
    # Ele será adicionado na chamada self.play()
    return Succession(*animations, lag_ratio=1)


class Soma_Definicao(Scene):
    def construct(self):
        definitions = self.create_definitions_display()
        self.play(Write(definitions))
        self.wait(1)

        self.animate_recursive_steps(definitions)
        self.wait(3)

    def create_definitions_display(self):
        """Creates and arranges the definition texts for addition."""
        def1 = VGroup(
            Text("(1)", font_size=30),
            Text("soma(A, 0) = A", font_size=36)
        ).arrange(RIGHT, buff=0.3)

        def2 = VGroup(
            Text("(2)", font_size=30),
            Text("soma(0, B) = B", font_size=36)
        ).arrange(RIGHT, buff=0.3)

        def3 = VGroup(
            Text("(3)", font_size=30),
            Text("soma(A, B) = soma(A+1, B-1)", font_size=36)
        ).arrange(RIGHT, buff=0.3)

        definitions_group = VGroup(def1, def2, def3)
        definitions_group.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        definitions_group.to_edge(UP + LEFT, buff=1.0)

        return definitions_group

    def animate_recursive_steps(self, definitions):
        """Animates the evaluation of soma(4, 3) with the final layout."""
        #a, b = 4, 3 #???
        a, b = 3,2
        calculation_line = VGroup()

        current_expression = self.create_soma_expression(a, b)

        # --- CHANGE: Position the calculation line below the center ---
        # 1. Align it horizontally with the definitions on the left.
        current_expression.align_to(definitions, LEFT)
        # 2. Shift it vertically to be just below the screen's center.
        current_expression.shift(DOWN * 1.5)

        calculation_line.add(current_expression)
        self.play(Write(current_expression))
        self.wait(1)

        while b > 0:
            probe = current_expression.copy()
            probe.scale(36 / 34)
            probe_target_pos = RIGHT * 5.0

            # --- Probing animations ---
            # Alteração: ApplyMethod(probe.move_to, ...) -> probe.animate.move_to(...)
            # E adicionado 'aligned_edge=UP'
            # CORREÇÃO v0.19.1: Removido aligned_edge=UP (não suportado em animate.move_to)
            self.play(probe.animate.move_to(probe_target_pos))
            # Alteração: ApplyMethod(probe.align_to, ...) -> probe.animate.align_to(...)
            self.play(probe.animate.align_to(definitions[0], UP))
            # CORREÇÃO v0.19.1: get_part_by_text() substituído por seleção direta de caractere
            box_def = SurroundingRectangle(definitions[0][1][9:10], color=RED)  # caractere "0"
            # CORREÇÃO v0.19.1: get_part_by_text() substituído - usar o texto completo do probe
            box_probe = SurroundingRectangle(probe, color=RED)
            # Alteração: ShowCreation -> Create
            self.play(Create(box_def), Create(box_probe))
            # Alteração: Adicionado run_time=0.3 à chamada play
            self.play(get_shake_animation(box_probe.copy()), run_time=0.3)
            self.play(FadeOut(box_def), FadeOut(box_probe))

            # Alteração: ApplyMethod -> .animate
            self.play(probe.animate.align_to(definitions[1], UP))
            # CORREÇÃO v0.19.1: get_part_by_text() substituído por seleção direta de caractere
            box_def = SurroundingRectangle(definitions[1][1][9:10], color=RED)  # caractere "0"
            # CORREÇÃO v0.19.1: get_part_by_text() substituído - usar o texto completo do probe
            box_probe = SurroundingRectangle(probe, color=RED)
            # Alteração: ShowCreation -> Create
            self.play(Create(box_def), Create(box_probe))
            # Alteração: Adicionado run_time=0.3 à chamada play
            self.play(get_shake_animation(box_probe.copy()), run_time=0.3)
            self.play(FadeOut(box_def), FadeOut(box_probe))

            # Alteração: ApplyMethod -> .animate
            self.play(probe.animate.align_to(definitions[2], UP))

            # --- Rule 3 Success ---
            # CORREÇÃO v0.19.1: get_part_by_text() substituído por seleção de substring
            lhs_rule3 = definitions[2][1][0:10]  # "soma(A, B)"
            success_box = SurroundingRectangle(lhs_rule3, color=GREEN, buff=0.1)
            # Alteração: ShowCreation -> Create
            self.play(Create(success_box))
            self.wait(0.5)
            self.play(FadeOut(probe))

            # --- Explicit substitution animation ---
            lhs_copy = current_expression.copy().scale(36 / 34)
            lhs_copy.next_to(lhs_rule3, DOWN, buff=0.3)
            self.play(Write(lhs_copy))
            self.wait(0.5)

            # CORREÇÃO v0.19.1: get_part_by_text() substituído por seleção de substring
            rhs_rule3 = definitions[2][1][13:27]  # "soma(A+1, B-1)"
            temp_equals = Text("=", font_size=36).next_to(lhs_copy, RIGHT, buff=0.2)
            intermediate_expr = Text(f"soma({a}+1, {b}-1)", font_size=36, color=GREEN)
            intermediate_expr.next_to(temp_equals, RIGHT, buff=0.2)
            self.play(Write(temp_equals))
            self.play(Write(intermediate_expr))
            self.wait(1)

            self.play(FadeOut(success_box))

            temp_substitution_group = VGroup(lhs_copy, temp_equals, intermediate_expr)

            # --- Add elements to the main calculation line ---
            equals_sign = Text("=").next_to(current_expression, RIGHT, buff=0.3)
            rule_num = Text("(3)", font_size=25, color=GREEN).next_to(equals_sign, UP, buff=0.05)
            self.play(Write(equals_sign))
            self.play(Write(rule_num))

            a += 1
            b -= 1

            next_expression = self.create_soma_expression(a, b).next_to(equals_sign, RIGHT, buff=0.3)

            self.play(Transform(temp_substitution_group, next_expression))
            self.remove(temp_substitution_group)
            self.add(next_expression)

            calculation_line.add(equals_sign, rule_num, next_expression)
            current_expression = next_expression
            self.wait(1)

        # --- Base Case Step ---
        probe = current_expression.copy()
        probe.scale(36 / 34)
        probe_target_pos = RIGHT * 5.0
        # Alteração: ApplyMethod -> .animate e 'aligned_edge=UP'
        # CORREÇÃO v0.19.1: Removido aligned_edge=UP (não suportado em animate.move_to)
        self.play(probe.animate.move_to(probe_target_pos))
        # Alteração: ApplyMethod -> .animate
        self.play(probe.animate.align_to(definitions[0], UP))
        success_box = SurroundingRectangle(definitions[0], color=GREEN, buff=0.1)
        # Alteração: ShowCreation -> Create
        self.play(Create(success_box))
        self.wait(0.5)
        self.play(FadeOut(probe), FadeOut(success_box))

        equals_sign = Text("=").next_to(current_expression, RIGHT, buff=0.3)
        rule_num = Text("(1)", font_size=25, color=GREEN).next_to(equals_sign, UP, buff=0.05)
        final_result = Text(str(a), font_size=34).next_to(equals_sign, RIGHT, buff=0.3)
        self.play(Write(equals_sign))
        self.play(Write(rule_num))
        self.play(Write(final_result))
        self.wait(1)

        calculation_line.add(equals_sign, rule_num, final_result)
#        final_box = SurroundingRectangle(calculation_line, color=GREEN, buff=0.2)
        final_box = SurroundingRectangle(calculation_line, color=YELLOW, buff=0.2)
        # Alteração: ShowCreation -> Create
        self.play(Create(final_box))

    def create_soma_expression(self, a, b, font_size=34):
        """Creates a single Text mobject for expressions like "soma(a, b)"."""
        expression = Text(f"soma({a}, {b})", font_size=font_size)
        return expression
