from manimlib import *
import numpy as np
import random


# --- Corrected Manimlib Shake Animation ---
def get_shake_animation(mobject, max_shake_distance=0.05, num_shakes=10):
    """
    Creates a sequence of rapid movements for a shake effect.
    Uses Succession to ensure animations play one after another.
    """
    # Get the original starting position
    start_pos = mobject.get_center()

    # Create a list of absolute positions for the object to jump to
    shake_positions = []
    for _ in range(num_shakes):
        dx = random.uniform(-max_shake_distance, max_shake_distance)
        dy = random.uniform(-max_shake_distance, max_shake_distance)
        # Each shake position is relative to the original center
        shake_positions.append(start_pos + np.array([dx, dy, 0]))

    # Create an animation for each jump
    animations = []
    for pos in shake_positions:
        animations.append(ApplyMethod(mobject.move_to, pos))

    # Add the final animation to return to the start
    animations.append(ApplyMethod(mobject.move_to, start_pos))
    animations.append(FadeOut(mobject))

    # Succession plays these animations one after another very quickly.
    return Succession(*animations, run_time=0.3, lag_ratio=1)


class Subtracao_Definicao(Scene):

    def grid(self):
        SCENE_WIDTH = 14.222  # MUnits
        SCENE_HEIGHT = 8  # MUnits
        GRID_STEP = 0.5  # The spacing for the finer grid lines and labels

        # 1. Set up camera based on configuration
        self.camera.frame_width = SCENE_WIDTH
        self.camera.frame_height = SCENE_HEIGHT

        # 2. Define dynamic ranges based on scene dimensions
        # The grid will extend from the center to the edges of the frame
        x_axis_range = np.floor(SCENE_WIDTH / 2)
        y_axis_range = np.floor(SCENE_HEIGHT / 2)

        # 3. Define visual properties
        grid_color = GREY
        grid_stroke_width = 1.0
        label_font_size = 12

        # 4. Create the grid that adapts to the scene size
        # This NumberPlane will act as our comprehensive grid
        grid = NumberPlane(
            x_range=(-x_axis_range, x_axis_range, GRID_STEP),
            y_range=(-y_axis_range, y_axis_range, GRID_STEP),
            #x_length=SCENE_WIDTH,
            #y_length=SCENE_HEIGHT,
            background_line_style={
                "stroke_color": grid_color,
                "stroke_width": grid_stroke_width,
                "stroke_opacity": 0.5
            },
            faded_line_ratio=1,
            axis_config={
                "stroke_opacity": 1,
                "stroke_width": 2,
                "color": GREY,
            }  # Hide default axes
        )

        # 5. Create dynamic labels for the grid
        # The labels are generated based on the calculated ranges

        # Create labels for the x-axis
        x_labels = VGroup()
        for i in np.arange(-x_axis_range, x_axis_range + GRID_STEP, GRID_STEP):
            if i != 0:  # Avoid label at origin
                x_labels.add(
                    Text(str(i), font_size=label_font_size)
                    .next_to(grid.c2p(i, 0), DOWN, buff=0.1)
                )

        # Create labels for the y-axis
        y_labels = VGroup()
        for i in np.arange(-y_axis_range, y_axis_range + GRID_STEP, GRID_STEP):
            if i != 0:  # Avoid label at origin
                y_labels.add(
                    Text(str(i), font_size=label_font_size)
                    .next_to(grid.c2p(0, i), LEFT, buff=0.1)
                )

        self.add(grid, x_labels, y_labels)

    def definicoes(self) -> None:

        # Create the Text objects without positioning them yet
        self.subA0 = Text("subtracao(A, 0) = A", font_size=30)
        self.sub0B = Text("subtracao(0, B) = B", font_size=30)
        self.subAB = Text("subtracao(A, B) = subtracao(A - 1, B - 1)", font_size=30)

        # Group the text objects in the desired vertical order
        definitions_group = VGroup(self.subA0, self.sub0B, self.subAB)

        # Arrange the items in the group vertically (DOWN),
        # aligning them by their left edge.
        # buff controls the spacing between them.
        definitions_group.arrange(DOWN, aligned_edge=LEFT, buff=0.8)

        # Now you can position the entire group wherever you want on the screen
        definitions_group.move_to((-3, 1.5, 0))

        # Add the entire group to the scene
        self.play(Write(definitions_group))

    def subtracao(self):

        # 1. Create the text mobject and place it at the bottom of the screen
        sub52 = Text("subtracao(5, 2)", font_size=48).move_to(DOWN * 3)

        # 2. Animate the text appearing on screen (like being written)
        self.play(Write(sub52))

        # 3. Animate the text growing in size
        self.play(sub52.animate.scale(1.5))
        self.wait(0.5)

        # 4. Animate the text shrinking back to its original size WHILE moving to its final destination
        #    Manim handles animating multiple properties of the same object simultaneously like this.
        self.play(
            sub52.animate.scale(1/1.5).align_to(self.subAB, LEFT),
        )
        self.wait(1)

        # --- PROBE 1 ---
        probe = sub52.copy()
        # Use ApplyMethod to animate the next_to() call
        self.play(ApplyMethod(probe.next_to, self.subA0, RIGHT, {"buff": 1.5}))
        self.wait()

        part_A = self.subA0.get_part_by_text("A")
        part_5 = probe.get_part_by_text("5")

        box_A = SurroundingRectangle(part_A, color=GREEN)
        box_5 = SurroundingRectangle(part_5, color=GREEN)
        self.play(ShowCreation(box_A), ShowCreation(box_5))
        self.wait()

        part_0 = self.subA0.get_part_by_text("0")
        part_2 = probe.get_part_by_text("2")

        new_box_A = SurroundingRectangle(part_0, color=RED)
        new_box_5 = SurroundingRectangle(part_2, color=RED)
        self.play(Transform(box_A, new_box_A), Transform(box_5, new_box_5))

        self.remove(new_box_5)
        self.play(get_shake_animation(box_5))
        self.play(FadeOut(probe), FadeOut(new_box_5), FadeOut(box_A), FadeOut(box_5))
        self.wait()

        # --- PROBE 2 ---
        probe = sub52.copy()
        self.play(ApplyMethod(probe.next_to, self.sub0B, RIGHT, {"buff": 1.5}))
        self.wait()

        part_0B_arg1 = self.sub0B.get_part_by_text("0")
        part_5_arg1 = probe.get_part_by_text("5")

        box_0 = SurroundingRectangle(part_0B_arg1, color=RED)
        box_5 = SurroundingRectangle(part_5_arg1, color=RED)
        self.play(ShowCreation(box_0), ShowCreation(box_5))
        self.play(get_shake_animation(box_5))
        self.play(FadeOut(probe), FadeOut(box_0), FadeOut(box_5))
        self.wait()

        # --- PROBE 3 ---
        probe = sub52.copy()
        self.play(ApplyMethod(probe.next_to, self.subAB, RIGHT, {"buff": 1.5}))
        self.wait()

        success_box = SurroundingRectangle(self.subAB, color=YELLOW, buff=0.2)
        self.play(ShowCreation(success_box))
        self.play(FadeOut(probe))

    def construct(self):
        #self.grid()
        self.definicoes()
        self.wait(2)
        self.subtracao()
        self.wait(3)
