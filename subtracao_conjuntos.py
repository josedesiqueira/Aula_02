from manimlib import *
from numpy import *

class Subtracao_Conjuntos(Scene):


    """def setup(self):
        # Set aspect ratio to 16:9
        self.camera.frame_width = 16
        self.camera.frame_height = 9
        # Move camera back if needed
        self.camera.frame_center = np.array([0, 0, 0])
        # Optional: if you need to zoom out, increase this value
        self.camera.scale(1.0)"""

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

    def subtracao(self):

        e1 = Ellipse(width=3, height=6, color=WHITE, fill_opacity=0)
        e2 = Ellipse(width=3, height=6, color=WHITE, fill_opacity=0)

        self.add(Group(e1, e2).arrange(buff=4))

        pontos_esq = []
        for i in range(1, 6):
            pontos_esq.append(Dot(color=WHITE, radius=0.08).move_to((-3.5, 3 - i, 0)))

        pontos_dir = []
        for i in range(1, 4):
            pontos_dir.append(Dot(color=WHITE, radius=0.08).move_to((3.5, 3 - i, 0)))

        self.add(*pontos_esq)
        self.add(*pontos_dir)

        x = Text("A", font_size=30).to_edge(UP).to_edge(LEFT, buff=4)
        y = Text("B", font_size=30).to_edge(UP).to_edge(RIGHT, buff=4)
        self.add(x, y)

        self.wait(2)

        for f in range(1, 4):
            flecha = (CurvedArrow(array([-3.3, 3 - f, 0]), array([3.3, 3 - f, 0]), angle=-PI / 6, color=WHITE))
            menos1esq = Text(text="-1", font_size=15).move_to((-3.5, 2.8 - f, 0))
            menos1dir = Text(text="-1", font_size=15).move_to((3.5, 2.8 - f, 0))
            # flecha = GrowArrow(Arrow(((-2.8, 3 - f, 0), (2.8, 3 - f, 0), color=WHITE))
            self.add(menos1esq)
            self.play(ShowCreation(flecha))
            self.add(menos1dir)
            animations = AnimationGroup(
                FadeOut(menos1esq),
                FadeOut(pontos_esq[f - 1]),
                FadeOut(flecha),
                FadeOut(menos1dir),
                FadeOut(pontos_dir[f - 1])
            )
            self.play(animations, run_time=1)
            self.wait(0.2)

    def a_menos_b(self):
        # Calculate width and height based on corner positions
        width = abs(-4 - (-3))  # = 1.0
        height = abs(-2.5 - (-0.5))  # = 1.75

        # Calculate center position
        center_x = (-4 - 3) / 2  # = -3.0
        center_y = (-2.5 + -0.5) / 2  # = -1.625

        square = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.1,  # Adjust radius as needed
            fill_opacity=0,
            stroke_color=YELLOW
        ).move_to([center_x, center_y, 0])  # Move to calculated center

        # Add it to the scene
        self.play(DrawBorderThenFill(square))

        text = Text(
            "A-B",
            color=BLACK,  # Black text for contrast against yellow
            font_size=24  # Adjust size as needed
        ).move_to([-3.5, -0.35, 0])

        self.add(text)

    def construct(self):
        self.grid()
        self.subtracao()
        self.wait(1)
        self.a_menos_b()
        self.wait(1)

