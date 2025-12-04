from manim import *


class AlgorithmCharacteristics(Scene):

	# initialization of elements
	def start(self):
		# initialization of initial elements
		self.title = Text("Algoritmo", font_size=48)
		self.box = Square(side_length=3, color=BLUE)
		self.input = Text("Entrada", font_size=28).shift(LEFT * 3)
		self.input_arrow = Arrow(self.input.get_right(), self.box.get_left(), buff=0.1)
		self.output = Text("Saída", font_size=28).shift(RIGHT * 3)
		self.output_arrow = Arrow(self.box.get_right(), self.output.get_left(), buff=0.1)
		# Characteristics
		characteristics_raw = [
			"1. Transforma entrada em saída",
			"2. Pode não funcionar para certas entradas",
			"3. Decomposto em passos elementares",
			"4. Mesma saída para mesma entrada",
			"5. Produz saída em tempo finito",
			"6. Pode não produzir saída"
		]
		self.characteristics = [Text(c, font_size=28).to_corner(UP+LEFT) for c in characteristics_raw]


	# helper functions
	def change_input(
			self, 
			new_input, new_output, 
			input_color=WHITE, output_color=WHITE,
			input_shift=0, output_shift=0,
	):
		self.play(
			Transform(
				self.input, 
				Text(new_input, font_size=28, color=input_color).shift(LEFT * 3).shift(RIGHT * input_shift)
			),
			Transform(
				self.output, 
				Text(new_output, font_size=28, color=output_color).shift(RIGHT * 3).shift(RIGHT * output_shift)
			)
		)


	# characteristic animations

	def char1(self):
		self.play(Write(self.title))
		self.wait(1)
		self.play(
			self.title.animate.scale(0.5), DrawBorderThenFill(self.box), Write(self.characteristics[0]),
			Write(self.input), GrowArrow(self.input_arrow), 
			Write(self.output), GrowArrow(self.output_arrow)
		)
		self.wait(1)
		self.play(FadeOut(self.characteristics[0]))

	def char2(self):
		invalid_input = Text("Entrada Inválida", color=RED, font_size=28).shift(LEFT * 4)
		input_arrow_copy = self.input_arrow.copy()
		invalid_input_arrow = Arrow(invalid_input.get_right(), self.box.get_left(), buff=0.1, color=RED)
		cross = Cross(self.output, color=RED)
		# animation of characteristic 2
		self.play(
			Write(self.characteristics[1]), 
			Transform(self.input, invalid_input), Transform(self.input_arrow, invalid_input_arrow),
			FadeIn(cross)
		)
		self.wait(1)
		self.play(
			FadeOut(self.characteristics[1]), FadeOut(cross),
			Transform(self.input, Text("Entrada", font_size=28).shift(LEFT * 3)), 
			Transform(self.input_arrow, input_arrow_copy)
		)
    
	def char3(self):
		# Reduce input and output text to represent abstraction
		new_input = Text("E", font_size=28).shift(LEFT * 3)
		new_output = Text("S", font_size=28).shift(RIGHT * 3)
		self.play(
			Write(self.characteristics[2]),
			FadeOut(self.title), 
			Transform(self.input, new_input), 
			Transform(self.output, new_output),
			Transform(self.input_arrow, Arrow(new_input.get_right() + RIGHT*0.1, self.box.get_left(), buff=0.1)),
			Transform(self.output_arrow, Arrow(self.box.get_right(), new_output.get_left() + LEFT*0.1, buff=0.1))
		)
		# divide the box into 3 steps 
		divided_box = VGroup(
			Line(self.box.get_top(), self.box.get_bottom(), color=BLUE).shift(LEFT*0.5),
			Line(self.box.get_top(), self.box.get_bottom(), color=BLUE).shift(RIGHT*0.5),
		)
		steps = VGroup(
			Text("1", font_size=24).move_to(self.box.get_center()).shift(LEFT*1),
			Text("...", font_size=24).move_to(self.box.get_center()),
			Text("n", font_size=24).move_to(self.box.get_center()).shift(RIGHT*1)
		)
		self.play(Create(divided_box), FadeIn(steps))
		# show input passing through steps and outputting
		input_step = self.input.copy().move_to(steps[0].get_center()).shift(DOWN*0.5)
		output_step = self.output.copy().move_to(steps[2].get_center()).shift(DOWN*0.5)
		input_copy = self.input.copy()
		self.play(Transform(input_copy, input_step))
		self.play(Transform(input_copy, output_step, run_time=2))
		self.play(Transform(input_copy, self.output))
		# finish characteristic 3
		self.play(
			FadeOut(input_copy), FadeOut(self.characteristics[2]), FadeOut(divided_box), FadeOut(steps), 
			FadeIn(self.title)
		)

	def char4(self):
		self.play(Write(self.characteristics[3]))
		# change self.input
		self.change_input("E₁", "S₁")
		self.change_input("E₂", "S₂")
		self.change_input("E₁", "S₁")
		self.change_input("E", "S")
		self.play(FadeOut(self.characteristics[3]))

	def char5(self):
		self.play(Write(self.characteristics[4]), FadeOut(self.title))
		input_copy = self.input.copy()
		output_copy = self.output.copy().shift(DOWN*2)
		self.play(input_copy.animate.shift(DOWN*2))
		# subdividing box
		def subdivide_box_animation(depth, time, input_copy, box):
			levels = VGroup()
			queue = [(box.get_center(), box.get_width())]
			def subdivide_box(center, side: float):
				subdivisions = VGroup(
					Line(center + UP*side/2, center + DOWN*side/2, color=BLUE),
					Line(center + LEFT*side/2, center + RIGHT*side/2, color=BLUE)
				)
				queue.append((center + UP*side/4 + LEFT*side/4, side/2))
				queue.append((center + UP*side/4 + RIGHT*side/4, side/2))
				queue.append((center + DOWN*side/4 + LEFT*side/4, side/2))
				queue.append((center + DOWN*side/4 + RIGHT*side/4, side/2))
				return subdivisions
			for i in range(depth):
				level = VGroup()
				for ii in range(4**i):
					current = queue.pop(0)
					level.add(subdivide_box(*current))
				self.play(Create(level), input_copy.animate.shift(RIGHT/2**i), run_time=time/depth)
				levels.add(level)
			return levels
		subdivisions = subdivide_box_animation(6, 10, input_copy, self.box)
		self.play(FadeOut(subdivisions), Transform(input_copy, output_copy))
		self.wait(1)
		self.play(FadeOut(self.characteristics[4]), FadeOut(input_copy), FadeIn(self.title), FadeOut(output_copy))
    
	def char6(self):
		self.play(Write(self.characteristics[5]))
		self.change_input("E?", "None", output_color=YELLOW, output_shift=0.2)
		self.wait(1)
		self.play(FadeOut(self.characteristics[5]))


	# final animation
	def construct(self):
		# characteristic animations
		self.start()
		self.char1()
		self.char2()
		self.char3()
		self.char4()
		self.char5()
		self.char6()
		# end
		self.play(
			FadeOut(self.input), 
			FadeOut(self.input_arrow), 
			FadeOut(self.output), 
			FadeOut(self.output_arrow)
		)
		self.play(Uncreate(self.box))
		self.wait(2)
