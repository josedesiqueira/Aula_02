# Imagens-e-animacoes-do-Manim

Versão do Manim a ser usada em IPC EAD (ManinmGL) : https://github.com/3b1b/manim#using-manim
Receita do Hélio Victor para instalar e fazer funcionar o ManimGL (29/8/2025):

No Ubuntu/Debian, use:
sudo apt-get install libpango1.0-dev

O comando original proposto está obsoleto:
sudo apt-get install libpangocairo-1.0-0 libpangocairo-1.0-dev
Dá o erro:
E: Impossível encontrar o pacote libpangocairo-1.0-dev
E: Impossível achar qualquer pacote com o glob 'libpangocairo-1.0-dev'
E: Não foi possível encontrar o pacote através da expressão regular 'libpangocairo-1.0-dev'


No Fedora ou derivados, use:
sudo dnf install pango-devel cairo-devel

Como não tenho Fedora, não sei se o comando acima está obsoleto

Depois disso instalado, basta dar pip install manim e tudo funciona.

Pra quem usa windows, basta dar o comando WSL que vem com o ubuntu
e depois instalar esses pacotes do pangocairo e dar pip install manim.

![Manim funcionando](tutorial_manim/Manim-instalado-e-funcionando-por-Hélio-Victor.jpg)

# Renderizar videos
Inicialmente, crie ou ative o ambiente virtual para executar o manim (no meu caso, chamei o ambiente virtual (venv, de virtual environment) de manim-venv. O manim-venv é um diretório com as biliotecas necessárias para rodar o manim no venv criado, além do comando manim para renderizar os vídeos a partir dos scripts. Teste se o manim foi ativado com o script testa-comando-manim.sh

Para renderizar apenas um arquivo de vídeo (uma cena), utilize o comando:
python -m manim render soma_definicao_scene.py Soma_Definicao -pqh

Para renderizar todos os videos no diretório execute o script ``videos/render_all.sh``.
Para deletar todos os arquivos de videos execute o script ``videos/clear_all.sh``.

Os scripts são arquivos bash e, para executar cada um, é necessário realizar:
```bash
chmod +x 'script_name'.sh
./'script_name'.sh
```
