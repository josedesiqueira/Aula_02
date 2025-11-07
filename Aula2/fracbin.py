from manim import *
import numpy as np

# --- CONFIGURATION ---
# Change these values to alter the scene's dimensions
SCENE_WIDTH = 14.22  # MUnits
SCENE_HEIGHT = 8  # MUnits
GRID_STEP = 0.5  # The spacing for the finer grid lines and labels

class FractionToBinary(Scene):

    def construct(self):
        #self.grade()
        self.intro()
        self.operacao()
        

    def grade(self):
        # 1. Set up camera based on configuration
        self.camera.frame_width = SCENE_WIDTH
        self.camera.frame_height = SCENE_HEIGHT

        # 2. Define dynamic ranges based on scene dimensions
        # The grid will extend from the center to the edges of the frame
        x_axis_range = np.floor(SCENE_WIDTH / 2)
        y_axis_range = np.floor(SCENE_HEIGHT / 2)

        # 3. Define visual properties
        grid_color = GRAY
        grid_stroke_width = 1.0
        label_font_size = 12

        # 4. Create the grid that adapts to the scene size
        # This NumberPlane will act as our comprehensive grid
        grid = NumberPlane(
            x_range=(-x_axis_range, x_axis_range, GRID_STEP),
            y_range=(-y_axis_range, y_axis_range, GRID_STEP),
            x_length=SCENE_WIDTH,
            y_length=SCENE_HEIGHT,
            background_line_style={
                "stroke_color": grid_color,
                "stroke_width": grid_stroke_width,
            },
            axis_config={"stroke_opacity": 0}  # Hide default axes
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

        # 6. Add all elements to the scene
        self.add(grid, x_labels, y_labels)
        self.wait(2)


    def intro(self):
        titulo = Text("Conversão de um número fracionário decimal para binário", font_size=30)
        titulo.to_edge(UP)
        titulo.to_edge(LEFT, buff = 0.4)

        sublinhado1 = Underline(titulo,color=RED,stroke_width=6)
        
        self.play(Write(titulo), runtime = 0.3)
        self.play(Create(sublinhado1), runtime = 0.3)
        

    def retangulo(self, grupo, base):

        # Explicação da multiplicação
        if base:
            cor = RED
            explanation_text = Text("Operação finalizada", font_size = 20)
        
        else:
            cor = YELLOW
            explanation_text = Text("Apenas a parte fracionária\né multiplicada por 2", font_size = 20)

        retangulo = SurroundingRectangle(grupo[2:], color=cor, buff=0.2)

        explanation_text.next_to(retangulo, RIGHT, buff=0.8)

        arrow = Arrow(
        start=retangulo.get_right(), 
        end=explanation_text.get_left(), 
        color=cor,
        buff=0.1 # Pequeno buffer para não tocar as bordas
        )

        self.play(Create(retangulo), Create(arrow), Write(explanation_text), runtime = 0.2)
        self.wait(0.3)

        self.play(FadeOut(retangulo), FadeOut(arrow), FadeOut(explanation_text), runtime = 0.2)

    
    def operacao(self):
        # Valor inicial (parte fracionária)
        num = 0.8125
        fractional_part = num
        
        # O número decimal completo para a primeira linha
        current_num = fractional_part
        

        # Inicia a posição vertical para a primeira linha da operação
        y_position = 2

        # Primeira linha 
        line1_text = Text(f"{current_num}", font_size = 28).move_to(np.array([-5, y_position, 0]))
        self.play(Write(line1_text), run_time=0.2)

        self.wait(1)

        grupo = VGroup(line1_text)

        self.retangulo(line1_text, False)

        num_ite = 0


        # Loop para a multiplicação sucessiva enquanto a parte fracionária for diferente de zero
        while fractional_part != 0:
        
            
            line1_text = Text(f"{current_num:.4f}", font_size = 28).move_to(np.array([-5, y_position, 0]))

            # Símbolo de multiplicação (×) e o multiplicador (2)
            multiplier_text = Text("× 2", font_size = 28).next_to(line1_text, DOWN, buff=0.25, aligned_edge= LEFT)

            
            # Linha de separação (resultado)
            line_separator = Line(LEFT, RIGHT).next_to(line1_text, DOWN, buff=0.8)
            
            # O resultado da multiplicação
            result = current_num * 2
            
            # Formata o resultado para exibição 
            # Separa o bit binário (parte inteira) com cor diferente (amarelo)
            result_text = Text(f"{result}", font_size = 28)
            result_text.next_to(line_separator, DOWN, buff=0.25)
            result_text.align_to(line1_text, LEFT)

            grupo.add(result_text)

            # Agrupa os mobjects desta etapa para animar e posicionar
            current_step_group = VGroup(
                multiplier_text, 
                line_separator, 
                result_text
            )
            
            for linha in current_step_group:
                self.play(Write(linha), run_time=0.3)

            if num_ite <= 2:
                self.retangulo(current_step_group[2], False)
            else:
                self.retangulo(current_step_group[2], True)


            
            # Atualiza o valor para o próximo loop (apenas a parte fracionária)
            parte_int = int(result)
            fractional_part = result - parte_int 
            current_num = fractional_part
            y_position -= 1.25
            num_ite += 1

        self.resultado(grupo)

    def resultado(self, grupo):

        seta = Arrow(
            end= np.array([-6.5, -3.25, 0]), 
            start= np.array([-6.5, 2.2, 0]), # Cria um ponto (0.01 UP)
            color=GREEN,
            buff=0.1 
        )

        self.play(Create(seta))

        conclusao = Text(f'0.8125₁₀ =', font_size = 24)
        conclusao.next_to(seta, RIGHT, buff=4)
        conclusao.align_to(seta, UP)
        self.play(Write(conclusao), run_time=0.5)

        resposta = Text('0.1101₂', font_size = 24)
        resposta.next_to(conclusao, RIGHT, buff=0.2)

        i = 0
        for linha in grupo:
            retangulo = SurroundingRectangle(linha[0], color= GREEN, buff=0.1)
            self.play(Create(retangulo), run_time=0.3)
            self.play(Write(resposta[i]), run_time=0.3) 
            if i == 0:
                self.play(Write(resposta[i + 1]), run_time=0.3) 
            self.play(FadeOut(retangulo))
            i = i + 1 if i != 0 else i + 2

        self.play(Write(resposta[-2:]), run_time=0.3) 

        
        self.wait(3)

