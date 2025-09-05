from manimlib import *
import numpy as np
import random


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
        animations.append(ApplyMethod(mobject.move_to, pos))

    animations.append(ApplyMethod(mobject.move_to, start_pos))
    animations.append(FadeOut(mobject))
    return Succession(*animations, run_time=0.3, lag_ratio=1)


class Soma_Definicao(Scene):
    """
    An animation demonstrating recursive addition (`soma`).
    """

    def construct(self):
        # 1. Set up the definitions on the left side of the screen
        definitions = self.create_definitions_display()
        self.play(Write(definitions))
        self.wait(1)

        # 2. Run the main animation for the calculation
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
        """Animates the evaluation of soma(4, 3) on a single line."""
        # --- CHANGE: Updated the initial values for the sum ---
        a, b = 4, 3

        calculation_line = VGroup()

        current_expression = self.create_sub_expression(a, b)

        # Position the first element correctly.
        current_expression.align_to(definitions, LEFT)
        current_expression.to_edge(DOWN, buff=0.5)

        calculation_line.add(current_expression)
        self.play(Write(current_expression))
        self.wait(1)

        # --- Recursive Steps Loop ---
        while b > 0:
            probe = current_expression.copy()
            probe.scale(36 / 34)

            probe_target_pos = RIGHT * 5.0

            # --- Probing animations ---
            self.play(ApplyMethod(probe.move_to, probe_target_pos, UP))
            self.play(ApplyMethod(probe.align_to, definitions[0], UP))
            box_def = SurroundingRectangle(definitions[0][1].get_part_by_text("0"), color=RED)
            box_probe = SurroundingRectangle(probe.get_part_by_text(str(b)), color=RED)
            self.play(ShowCreation(box_def), ShowCreation(box_probe))
            self.play(get_shake_animation(box_probe.copy()))
            self.play(FadeOut(box_def), FadeOut(box_probe))
            self.play(ApplyMethod(probe.align_to, definitions[1], UP))
            box_def = SurroundingRectangle(definitions[1][1].get_part_by_text("0"), color=RED)
            box_probe = SurroundingRectangle(probe.get_part_by_text(str(a)), color=RED)
            self.play(ShowCreation(box_def), ShowCreation(box_probe))
            self.play(get_shake_animation(box_probe.copy()))
            self.play(FadeOut(box_def), FadeOut(box_probe))
            self.play(ApplyMethod(probe.align_to, definitions[2], UP))

            # --- Rule 3 Success ---
            success_box = SurroundingRectangle(definitions[2], color=YELLOW, buff=0.1)
            self.play(ShowCreation(success_box))
            self.wait(0.5)

            # --- Show intermediate step below the rule ---
            intermediate_text = f"soma({a}+1, {b}-1)"
            intermediate_expr = Text(intermediate_text, font_size=36, color=YELLOW)

            # Position it below the right-hand side of the definition
            rhs_def3 = definitions[2][1].get_part_by_text("soma(A+1, B-1)")
            intermediate_expr.next_to(rhs_def3, DOWN, buff=0.3)
            self.play(Write(intermediate_expr))
            self.wait(1)

            # Fade out the highlights
            self.play(FadeOut(probe), FadeOut(success_box))

            # --- Add the next part of the equation to the line ---
            equals_sign = Text("=").next_to(current_expression, RIGHT, buff=0.3)
            rule_num = Text("(3)", font_size=25, color=YELLOW).next_to(equals_sign, UP, buff=0.05)
            self.play(Write(equals_sign), Write(rule_num))

            # Update values
            a += 1
            b -= 1

            # Create the final expression for this step
            next_expression = self.create_sub_expression(a, b).next_to(equals_sign, RIGHT, buff=0.3)

            # Transform the intermediate step into the final result
            self.play(Transform(intermediate_expr, next_expression))
            self.remove(intermediate_expr)
            self.add(next_expression)

            calculation_line.add(equals_sign, rule_num, next_expression)
            current_expression = next_expression
            self.wait(1)

        # --- Base Case Step ---
        probe = current_expression.copy()
        probe.scale(36 / 34)

        probe_target_pos = RIGHT * 5.0
        self.play(ApplyMethod(probe.move_to, probe_target_pos, UP))
        self.play(ApplyMethod(probe.align_to, definitions[0], UP))
        success_box = SurroundingRectangle(definitions[0], color=YELLOW, buff=0.1)
        self.play(ShowCreation(success_box))
        self.wait(0.5)
        self.play(FadeOut(probe), FadeOut(success_box))

        # --- Add the final result to the line ---
        equals_sign = Text("=").next_to(current_expression, RIGHT, buff=0.3)
        rule_num = Text("(1)", font_size=25, color=YELLOW).next_to(equals_sign, UP, buff=0.05)

        final_result = Text(str(a), font_size=34).next_to(equals_sign, RIGHT, buff=0.3)

        self.play(Write(equals_sign), Write(rule_num), Write(final_result))
        self.wait(1)

        calculation_line.add(equals_sign, rule_num, final_result)
        final_box = SurroundingRectangle(calculation_line, color=GREEN, buff=0.2)
        self.play(ShowCreation(final_box))

    def create_sub_expression(self, a, b, font_size=34):
        """
        Creates a single Text mobject for expressions like "soma(a, b)"
        to ensure consistent font sizing.
        """
        expression = Text(f"soma({a}, {b})", font_size=font_size)
        return expression