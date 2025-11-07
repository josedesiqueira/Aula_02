from manim import *


class ConversaoBinarioHex(Scene):
    def construct(self):
        fonte_mono = "Monospace"
        bin_str = "001011010100111010100011"

        # Título e binário
        titulo = Text("Representação Hexadecimal", font_size=48)
        subtitulo = Text("Conversão de binário para hexadecimal", font_size=32).next_to(titulo, DOWN, buff=0.3)
        self.play(FadeIn(titulo, shift=UP), Write(subtitulo))
        self.wait(0.2)

        binario_texto = Text(bin_str, font=fonte_mono, font_size=44)
        binario_texto.to_edge(UP, buff=0.8)
        self.play(
            FadeOut(subtitulo),
            titulo.animate.to_edge(UP, buff=0.3).shift(0.1 * UP),
        )
        self.play(Write(binario_texto.next_to(titulo, DOWN, buff=0.2)))

        # Agrupar em quartetos
        passo1 = Text("Passo 1: Agrupar em blocos de 4 bits", font_size=32).next_to(binario_texto, DOWN, buff=0.5)
        self.play(Write(passo1))

        grupos = VGroup(*[Text(bin_str[i:i+4], font=fonte_mono, font_size=44)
                          for i in range(0, len(bin_str), 4)])
        grupos.arrange(RIGHT, buff=0.35).move_to(binario_texto)
        braces = VGroup(*[Brace(g, DOWN, color=YELLOW) for g in grupos])

        # Evita morph confuso entre textos diferentes
        self.play(ReplacementTransform(binario_texto, grupos), Create(braces))
        self.play(FadeOut(passo1))

        # Mover para topo
        #self.play(
        #    grupos.animate.to_edge(UP, buff=1.0),
        #    braces.animate.next_to(grupos, DOWN, buff=0.15),
        #)

        passo2 = Text("Passo 2: Usar a tabela 4 bits → hexadecimal", font_size=32)
        passo2.next_to(braces, DOWN, buff=0.45)

        # Dados da tabela - STRINGS
        linhas = [
            ["0000", "0"], ["0001", "1"], ["0010", "2"], ["0011", "3"],
            ["0100", "4"], ["0101", "5"], ["0110", "6"], ["0111", "7"],
            ["1000", "8"], ["1001", "9"], ["1010", "a"], ["1011", "b"],
            ["1100", "c"], ["1101", "d"], ["1110", "e"], ["1111", "f"],
        ]

        cabec = ["binário", "hex", "", "binário", "hex"]
        tabela_dados = []
        for i in range(8):
            tabela_dados.append([
                linhas[i][0], f"0x{linhas[i][1]}",
                "", #" ",
                linhas[i + 8][0], f"0x{linhas[i + 8][1]}",
            ])

        tabela = Table(
            tabela_dados,
            col_labels=[Text(c, font=fonte_mono) for c in cabec],
            include_outer_lines=True,
            h_buff=1.0,
            v_buff=0.25,
            element_to_mobject=lambda s: Text(s, font=fonte_mono) if isinstance(s, str) else s,
        ).scale(0.65)

        thin = {"stroke_width": 1.2}  # adjust to taste (e.g., 0.8–1.5)
        tabela.set_style(**thin)
        tabela.get_vertical_lines().set_style(**thin)
        tabela.get_horizontal_lines().set_style(**thin)
        #tabela.get_outer_lines().set_style(**thin)

        tabela.next_to(passo2, DOWN, buff=1)
        self.play(Write(passo2), Create(tabela))

        # Conversão destacando linhas
        mapa_hex = {
            "0000": "0", "0001": "1", "0010": "2", "0011": "3",
            "0100": "4", "0101": "5", "0110": "6", "0111": "7",
            "1000": "8", "1001": "9", "1010": "a", "1011": "b",
            "1100": "c", "1101": "d", "1110": "e", "1111": "f",
        }

        # Linha fixa de destinos; um por grupo; não se sobrepõem
        #linha_destinos = VGroup(*[Dot() for _ in grupos])#.arrange(RIGHT, buff=0.65)
        #linha_destinos.move_to(grupos).shift(DOWN * 1.3)
        linha_destinos = []
        for i, _ in enumerate(grupos):
            linha_destinos.append(braces[i].get_center() - (0, 0.5, 0))

        # Onde os dígitos finais ficarão visíveis
        resultado_hex = VGroup()

        # Função auxiliar: retorna um VGroup envolvendo só as duas células da linha correspondente
        def highlight_para_binario(valor_bin: str):
            # procura primeira metade (coluna 1) e segunda metade (coluna 4)
            for r in range(1, 9):
                if tabela.get_entries((r, 1)).text == valor_bin:
                    c_bin = tabela.get_entries((r, 1))
                    c_hex = tabela.get_entries((r, 2))
                    return VGroup(c_bin, c_hex)
            for r in range(1, 9):
                if tabela.get_entries((r, 4)).text == valor_bin:
                    c_bin = tabela.get_entries((r, 4))
                    c_hex = tabela.get_entries((r, 5))
                    return VGroup(c_bin, c_hex)
            return None

        self.play(FadeOut(passo2)) ##

        for i, g in enumerate(grupos):
            # Destaque do grupo atual
            box_bin = SurroundingRectangle(g, color=BLUE, buff=0.08)
            self.play(Create(box_bin), run_time=0.5)

            # Destaque objetivo: somente as duas células (binário, hex) da linha correta
            alvo_celulas = highlight_para_binario(g.text)
            if alvo_celulas is not None:
                box_tab = SurroundingRectangle(alvo_celulas, color=GREEN, buff=0.06)
                self.play(Create(box_tab), run_time=0.5)
            else:
                box_tab = None

            # Animação sem sobrepor os anteriores:
            # 1) cria cópia do grupo binário
            copia = g.copy()
            # 2) move essa cópia até o destino i (abaixo)
            self.play(copia.animate.move_to(linha_destinos[i]), run_time=0.7)
            # 3) substitui pela letra final no mesmo local
            dig_final = Text(mapa_hex[g.text], font=fonte_mono, font_size=48, color=YELLOW)
            dig_final.move_to(linha_destinos[i])
            self.play(ReplacementTransform(copia, dig_final), run_time=0.6)
            resultado_hex.add(dig_final)

            # Limpa os destaques antes de seguir para o próximo
            fades = [FadeOut(box_bin)]
            if box_tab:
                fades.append(FadeOut(box_tab))
            self.play(*fades, run_time=0.5)
            self.wait(0.20)

        # Resultado final
        self.play(FadeOut(tabela), FadeOut(braces)) #FadeOut(passo2), FadeOut(braces))
        prefixo = Text("0x", font=fonte_mono, font_size=50)
        titulo_final = Text("Resultado final", font_size=34).move_to((0,-1,0))
        final = VGroup(prefixo, *[d.copy() for d in resultado_hex]).arrange(RIGHT, buff=0.08)
        final.next_to(titulo_final, DOWN, buff=0.7)

        self.play(Write(titulo_final))
        # Transforma cada dígito do resultado_hex para sua posição final (sem sobrepor)
        anims = []
        for i, d in enumerate(resultado_hex):
            alvo = final[i + 1]
            anims.append(ReplacementTransform(d, alvo))
        self.play(FadeIn(prefixo, shift=LEFT), *anims)
        caixa = SurroundingRectangle(final, color=ORANGE, buff=0.2)
        self.play(Create(caixa))
        self.wait(2)
        self.play(FadeOut(titulo_final), FadeOut(caixa), FadeOut(final), FadeOut(grupos), FadeOut(titulo))

