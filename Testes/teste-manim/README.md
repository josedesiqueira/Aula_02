Para instalar o Manim no Windows, segui as instruções do site https://docs.manim.community/en/stable/installation/uv.html
Mas, como tenho a versão 11.9 do Python instalada com Anaconda, perguntei à IA como fazer para
instalar o Manim no Windows e deu certo:

Como usar o Python do Anaconda
Abra o “Anaconda Prompt” ou ative o base no PowerShell/CMD:

No PowerShell: "C:\Users\Jose-de-Siqueira\anaconda3\Scripts\conda.exe" init powershell e reabra o terminal; depois conda activate base para que python aponte para C:\Users\Jose-de-Siqueira\anaconda3\python.exe.​

Confirme que está usando o Python do Anaconda:

where python e python --version devem mostrar o executável do Anaconda e versão 3.11.9.​

Crie um ambiente dedicado para o seu projeto (recomendado):

conda create -n manim311 python=3.11

conda activate manim311
Assim isola dependências e evita conflitos com o base.​

Instalar manim no conda
Via conda-forge: conda install -c conda-forge manim; isso puxa dependências nativas (pango, cairo, ffmpeg) já empacotadas para Windows, evitando compilações de manimpango.​

Ative o ambiente do projeto:

conda activate manim311

Ativar e usar
Depois da inicialização:

conda activate base ou conda create -n manim311 python=3.11 e conda activate manim311 para seu projeto.​

Confirme: where python e python --version devem apontar para anaconda3\python.exe com a versão do ambiente ativo.

Observações comuns
Se conda init não funcionar por política de execução, use Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned e reabra o PowerShell.​

No VS Code, reinicie o terminal integrado após conda init para aplicar o hook do PowerShell.​

Eu ainda tive um erro ao executar o comando de inicialização acima:

O arquivo C:\Users\Jose-de-Siqueira\Dropbox\PC\Documents\WindowsPowerShell\profile.ps1 não pode ser carregado. O
arquivo C:\Users\Jose-de-Siqueira\Dropbox\PC\Documents\WindowsPowerShell\profile.ps1 não está assinado digitalmente.
Não é possível executar este script no sistema atual. Para obter mais informações sobre como executar scripts e
definir a política de execução, consulte about_Execution_Policies at https://go.microsoft.com/fwlink/?LinkID=135170.

A IA respondeu:

Esse erro indica que o PowerShell está tentando carregar seu profile.ps1, mas a política de execução exige assinatura digital e bloqueia scripts não assinados, especialmente quando armazenados em pastas sincronizadas como Dropbox.​

Correção rápida e segura
Defina a política apenas para o usuário atual como RemoteSigned, permitindo scripts locais não assinados e bloqueando os baixados da internet sem “Unblock”:

No PowerShell como usuário normal: Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned.​

Feche e reabra o PowerShell para aplicar a política e recarregar o perfil.

Sucesso!
O carregamento de perfis pessoais e do sistema levou 682ms.
(base) PS C:\Users\Jose-de-Siqueira> python --version
Python 3.11.9
(base) PS C:\Users\Jose-de-Siqueira>
 Agora o powershel abre na base do Anaconda e com a versão corrreta do Python
 
Fiz os passos que a IA me indicou:

Próximos passos úteis
Crie um ambiente dedicado para seu projeto: conda create -n manim311 python=3.11 e depois conda activate manim311, isolando dependências do manim e evitando alterar o base.​

Instale o manim pelo conda-forge: conda install -c conda-forge manim, o que traz pango/cairo/ffmpeg empacotados e evita compilar manimpango no Windows.​

Segui as instruções do site do Manim CE https://docs.manim.community/en/stable/tutorials/quickstart.html
e renderizei o primeiro vídeo:

(manimCE) PS C:\Users\Jose-de-Siqueira\Dropbox\DCC\Cursos\Python\IPC_EAD\Desenvolvimento\Animacoes-do-Manim\teste-manim> manim -pql main.py CreateCircle
Manim Community v0.19.0

[10/18/25 22:25:42] ERROR                                                                              module_ops.py:106
                                CreateCircle is not in the script

                    INFO     Animation 0 : Using cached data (hash :                                cairo_renderer.py:89
                             2289379569_1170050232_223132457)
                    INFO     Animation 1 : Using cached data (hash :                                cairo_renderer.py:89
                             921762691_1381012039_557880437)
                    INFO     Animation 2 : Using cached data (hash :                                cairo_renderer.py:89
                             921762691_4132448990_557880437)
                    INFO     Combining to Movie file.                                           scene_file_writer.py:739
                    INFO                                                                        scene_file_writer.py:886
                             File ready at
                             'C:\Users\Jose-de-Siqueira\Dropbox\DCC\Cursos\Python\IPC_EAD\Desen
                             volvimento\Animacoes-do-Manim\teste-manim\media\videos\main\480p15
                             \DefaultTemplate.mp4'

                    INFO     Rendered DefaultTemplate                                                       scene.py:255
                             Played 3 animations
                    INFO     Previewed File at:                                                          file_ops.py:237
                             'C:\Users\Jose-de-Siqueira\Dropbox\DCC\Cursos\Python\IPC_EAD\Desenvolviment
                             o\Animacoes-do-Manim\teste-manim\media\videos\main\480p15\DefaultTemplate.m
                             p4'
							 
Para ver o vídeo, rodei o vlc no terminal PowerShell:

(manimCE) PS C:\Users\Jose-de-Siqueira\Dropbox\DCC\Cursos\Python\IPC_EAD\Desenvolvimento\Animacoes-do-Manim\teste-manim> & "C:\Program Files\VideoLAN\VLC\vlc.exe" ".\media\videos\main\480p15\DefaultTemplate.mp4" "--play-and-exit"

A IA foi extremamente útil para instalar e fazer funcionar o Manim no Windows.

A instalação do Manin CE e Manim GL no Mint 22.1 foi muito mais fácil que no Windows.

Execução do manim e erro de sincronização:

(manimCE) PS C:\Users\Jose-de-Siqueira\Dropbox\DCC\Cursos\Python\IPC_EAD\Desenvolvimento\Animacoes-do-Manim\Aula1> manim -pql .\bijecao.py

PermissionError: [WinError 32] O arquivo já está sendo usado por outro processo:
'C:\\Users\\Jose-de-Siqueira\\Dropbox\\DCC\\Cursos\\Python\\IPC_EAD\\Desenvolvimento\\Animacoes-do-Manim\\Aula1\\media\\
texts\\458cca29e2d7fd4c_.svg'

É preciso pausar a sincronização do Dropbox!