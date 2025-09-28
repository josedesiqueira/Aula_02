from manim import *

def setup_scene(scene, array, algorithm_name, code_lines):
    scene.cells = VGroup()
    title = Text(f"Ordenação por {algorithm_name}", font_size=28)
    scene.play(Write(title), run_time=0.5)
    scene.wait(0.5)
    scene.play(title.animate.to_corner(UL), run_time=0.5)
    scene.code = draw_code(scene, code_lines)
    draw_array(scene, array)
    return scene.code

def draw_array(scene, array, create_run_time=0.25):
    for number in array:
        box = Square(side_length=scene.cell_size)
        number_element = Text(str(number), font_size=36).move_to(box.get_center())
        scene.cells.add(VGroup(box, number_element))

    blank_cell = Square(side_length=scene.cell_size)
    scene.cells.add(VGroup(blank_cell))

    scene.cells.arrange(RIGHT, buff=0).move_to(RIGHT * 2.5)

    for cell in scene.cells:
        if len(cell) == 2:
            scene.play(Create(cell[0]), Write(cell[1]), run_time=create_run_time)
        else:
            scene.play(Create(cell[0]), run_time=create_run_time)

def draw_marker(scene, target_cell, position="UP", side="LEFT", create_run_time=0.4, label="'"):
    marker = Text(label, color=WHITE).scale(1.6)
    vertical = 1 if position == "UP" else -1
    horizontal = -1 if side == "LEFT" else 1
    pos = [
        target_cell.get_x() + horizontal * (scene.cell_size / 2) - 0.15 * horizontal,
        target_cell.get_y() + vertical * (scene.cell_size / 2),
        0,
    ]
    marker.move_to(pos)
    marker.set_opacity(0)
    if position == "UP":
        marker.rotate(PI)
    scene.add(marker)
    scene.play(marker.animate.set_opacity(1), run_time=create_run_time)
    return marker

def move_marker(scene, marker, from_idx, to_idx, run_time=0.25):
    if not (0 <= from_idx < len(scene.cells) and 0 <= to_idx < len(scene.cells)):
        return
    from_cell = scene.cells[from_idx][0]
    to_cell = scene.cells[to_idx][0]
    delta = to_cell.get_center() - from_cell.get_center()
    scene.play(marker.animate.shift(delta), run_time=run_time)

def draw_changed_array(scene, data, run_time=0.5):
    old_number_anims = []
    new_number_anims = []

    for idx, number in enumerate(data["array"]):
        cell_square = scene.cells[idx][0]


        current_number_mob = scene.cells[idx][1]
        current_value = current_number_mob.text

        if current_value != str(number):  # Different number → replace
            # Fade out old
            old_number_anims.append(FadeOut(current_number_mob))

            # Create new number
            new_number_mob = Text(str(number), font_size=36).move_to(cell_square.get_center())
            scene.add(new_number_mob)
            scene.cells[idx] = VGroup(cell_square, new_number_mob)
            new_number_anims.append(FadeIn(new_number_mob))



    # Play animations
    if old_number_anims:
        scene.play(*old_number_anims, run_time=run_time)
    if new_number_anims:
        scene.play(*new_number_anims, run_time=run_time)



def draw_code(scene, lines):
    rendered_lines = []
    tab_size = 0.3
    for line in lines:
        indent_level = len(line) - len(line.lstrip("\t"))
        clean_line = line.lstrip("\t")
        text_mob = Text(clean_line, font_size=20)
        spacer = Rectangle(width=indent_level * tab_size, height=0.01, fill_opacity=0, stroke_opacity=0) if indent_level > 0 else VGroup()
        line_group = VGroup(spacer, text_mob).arrange(RIGHT, buff=0)
        rendered_lines.append(line_group)

    scene.code = VGroup(*rendered_lines).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
    scene.code.move_to(ORIGIN)
    scene.play(FadeIn(scene.code), run_time=0.6)
    scene.wait(0.4)
    scene.play(scene.code.animate.to_edge(LEFT, buff=0.6), run_time=0.6)
    return scene.code

def highlight_line(scene, code, line_idx, run_time=0.25):
    anims = []
    for i, line in enumerate(code):
        spacer, text = line
        target_opacity = 1.0 if i == line_idx or i in scene.persistent_lines else 0.35
        anims.append(text.animate.set_opacity(target_opacity))
    if anims:
        scene.play(*anims, run_time=run_time)
    scene.wait(0.5)

def show_comparison(scene, x, y, op="<", stay_time=1.0):
    if op == "<":
        result = isinstance(x, int) and isinstance(y, int) and (x < y)
    elif op == ">":
        result = isinstance(x, int) and isinstance(y, int) and (x > y)
    else:
        result = False

    comp_text = Text(f"{x} {op} {y}", font_size=26, color=YELLOW)
    symbol = Text("✓", font_size=30, color=GREEN) if result else Text("✗", font_size=30, color=RED)
    comp_group = VGroup(comp_text, symbol).arrange(RIGHT, buff=0.35)
    comp_group.next_to(scene.cells, DOWN, buff=0.9)
    comp_group.set_opacity(0)
    scene.add(comp_group)
    scene.play(comp_group.animate.set_opacity(1), run_time=0.18)
    scene.wait(stay_time)
    scene.play(FadeOut(comp_group), run_time=0.18)
    scene.remove(comp_group)

def finalize_scene(scene):
        to_remove = []
        for mob in scene.mobjects:
            if mob not in scene.cells and not isinstance(mob, Text):
                to_remove.append(mob)
            elif isinstance(mob, Text) and mob.get_text() != "":
                if mob not in scene.cells:
                    to_remove.append(mob)

        if to_remove:
            scene.play(*[FadeOut(mob) for mob in to_remove], run_time=0.5)

        for mob in scene.mobjects:
            if isinstance(mob, Line):
                scene.play(FadeOut(mob), run_time=0.25)

        scene.play(scene.cells.animate.move_to(ORIGIN), run_time=1.0)
        scene.wait(5)