from manim import *


class Subtracao_Definicao(Scene):
    def construct(self):
        definitions = self.create_definitions_display()
        self.play(Write(definitions))
        self.wait(1)

        self.animate_recursive_steps(definitions)
        self.wait(3)

    def create_definitions_display(self):
        """Creates and arranges the definition texts for subtraction."""

        # Def 1: subtracao(A, 0) = A
        def1_text = Text("subtracao(A, 0) = A", font_size=32)
        def1 = VGroup(
            Text("(1)", font_size=30),
            def1_text
        ).arrange(RIGHT, buff=0.3)

        # Def 2: subtracao(0, B) = B
        def2_text = Text("subtracao(0, B) = B", font_size=32)
        def2 = VGroup(
            Text("(2)", font_size=30),
            def2_text
        ).arrange(RIGHT, buff=0.3)

        # Def 3: subtracao(A, B) = subtracao(A-1, B-1)
        def3_text = Text("subtracao(A, B) = subtracao(A-1, B-1)", font_size=32)
        def3 = VGroup(
            Text("(3)", font_size=30),
            def3_text
        ).arrange(RIGHT, buff=0.3)

        definitions_group = VGroup(def1, def2, def3)
        definitions_group.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        definitions_group.to_edge(UP + LEFT, buff=1.0)

        return definitions_group

    def animate_recursive_steps(self, definitions):
        """Animates the evaluation of subtracao(5, 2) with the final layout."""
        a, b = 5, 2

        calculation_line = VGroup()

        current_expression = self.create_subtracao_expression(a, b)

        # Position the calculation line below the center
        current_expression.align_to(definitions, LEFT)
        current_expression.shift(DOWN * 1.5)

        calculation_line.add(current_expression)
        self.play(Write(current_expression))
        self.wait(1)

        while b > 0:
            probe = current_expression.copy()
            probe.scale(32 / 34)
            probe_target_pos = RIGHT * 5.0

            # --- Probing Definition 1 ---
            self.play(probe.animate.move_to(probe_target_pos, aligned_edge=UP))
            self.play(probe.animate.align_to(definitions[0], UP))

            # Indexing: Ajustado para o comprimento de "subtracao" (+5 chars que soma)
            # Na soma era [7], aqui é [12]
            target_0_def = definitions[0][1][12]

            # Indexing: "subtracao(A, B)"
            # "subtracao(" tem 10 chars.
            # Na soma o offset era 5. Aqui é 10.
            idx_b = 10 + len(str(a)) + 2 - 1
            target_b_probe = probe[idx_b]

            box_def = SurroundingRectangle(target_0_def, color=RED)
            box_probe = SurroundingRectangle(target_b_probe, color=RED)

            self.play(Create(box_def), Create(box_probe))

            # MODIFIED: More intense Wiggle (Igual ao arquivo da soma)
            self.play(
                Wiggle(
                    box_probe,
                    scale_value=1.4,
                    rotation_angle=0.02 * TAU,
                    n_wiggles=10
                ),
                Wiggle(
                    box_def,
                    scale_value=1.4,
                    rotation_angle=0.02 * TAU,
                    n_wiggles=10
                ),
                run_time=0.6
            )

            self.play(FadeOut(box_def), FadeOut(box_probe))

            # --- Probing Definition 2 ---
            self.play(probe.animate.align_to(definitions[1], UP))

            # Indexing: "subtracao(0, B) = B"
            # Na soma era [5], aqui é [10] (pois subtracao tem 5 letras a mais)
            target_0_def_2 = definitions[1][1][10]

            # Indexing: "subtracao(4, 3)" -> we want '4' (value a)
            # Na soma era [5], aqui é [10]
            target_a_probe = probe[10]

            box_def = SurroundingRectangle(target_0_def_2, color=RED)
            box_probe = SurroundingRectangle(target_a_probe, color=RED)

            self.play(Create(box_def), Create(box_probe))

            # MODIFIED: More intense Wiggle (Igual ao arquivo da soma)
            self.play(
                Wiggle(
                    box_probe,
                    scale_value=1.4,
                    rotation_angle=0.02 * TAU,
                    n_wiggles=10
                ),
                Wiggle(
                    box_def,
                    scale_value=1.4,
                    rotation_angle=0.02 * TAU,
                    n_wiggles=10
                ),
                run_time=0.6
            )

            self.play(FadeOut(box_def), FadeOut(box_probe))

            # --- Probing Definition 3 (Success) ---
            self.play(probe.animate.align_to(definitions[2], UP))

            # LHS of rule 3: "subtracao(A, B)"
            # Na soma era [0:10], aqui é [0:15] (offset +5)
            lhs_rule3 = definitions[2][1][0:15]

            success_box = SurroundingRectangle(lhs_rule3, color=GREEN, buff=0.1)

            self.play(Create(success_box))
            self.wait(0.5)
            self.play(FadeOut(probe))

            # --- Explicit substitution animation ---
            lhs_copy = current_expression.copy().scale(32 / 34)
            lhs_copy.next_to(lhs_rule3, DOWN, buff=0.3)
            self.play(Write(lhs_copy))
            self.wait(0.5)

            # RHS of rule 3: "subtracao(A-1, B-1)"
            # Na soma começava em [13:], aqui começa em [18:] (offset +5)
            rhs_rule3 = definitions[2][1][18:]

            temp_equals = Text("=", font_size=32).next_to(lhs_copy, RIGHT, buff=0.2)
            # Ajuste da cor para GREEN conforme o arquivo da soma
            intermediate_expr = Text(f"subtracao({a}-1, {b}-1)", font_size=32, color=GREEN)
            intermediate_expr.next_to(temp_equals, RIGHT, buff=0.2)
            self.play(Write(temp_equals))
            self.play(Write(intermediate_expr))
            self.wait(1)

            self.play(FadeOut(success_box))

            temp_substitution_group = VGroup(lhs_copy, temp_equals, intermediate_expr)

            # --- Add elements to the main calculation line ---
            equals_sign = Text("=").next_to(current_expression, RIGHT, buff=0.3)
            rule_num = Text("(3)", font_size=25, color=YELLOW).next_to(equals_sign, UP, buff=0.05)
            self.play(Write(equals_sign))
            self.play(Write(rule_num))

            a -= 1
            b -= 1

            next_expression = self.create_subtracao_expression(a, b).next_to(equals_sign, RIGHT, buff=0.3)

            self.play(Transform(temp_substitution_group, next_expression))
            self.remove(temp_substitution_group)
            self.add(next_expression)

            calculation_line.add(equals_sign, rule_num, next_expression)
            current_expression = next_expression
            self.wait(1)

        # --- Base Case Step ---
        probe = current_expression.copy()
        probe.scale(32 / 34)
        probe_target_pos = RIGHT * 5.0

        self.play(probe.animate.move_to(probe_target_pos, aligned_edge=UP))
        self.play(probe.animate.align_to(definitions[0], UP))

        success_box = SurroundingRectangle(definitions[0], color=YELLOW, buff=0.1)
        self.play(Create(success_box))
        self.wait(0.5)
        self.play(FadeOut(probe), FadeOut(success_box))

        equals_sign = Text("=").next_to(current_expression, RIGHT, buff=0.3)
        rule_num = Text("(1)", font_size=25, color=YELLOW).next_to(equals_sign, UP, buff=0.05)
        final_result = Text(str(a), font_size=34).next_to(equals_sign, RIGHT, buff=0.3)
        self.play(Write(equals_sign))
        self.play(Write(rule_num))
        self.play(Write(final_result))
        self.wait(1)

        calculation_line.add(equals_sign, rule_num, final_result)
        final_box = SurroundingRectangle(calculation_line, color=GREEN, buff=0.2)
        self.play(Create(final_box))

    def create_subtracao_expression(self, a, b, font_size=34):
        """Creates a single Text mobject for expressions like "subtracao(a, b)"."""
        expression = Text(f"subtracao({a}, {b})", font_size=font_size)
        return expression