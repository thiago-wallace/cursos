# pyinstaller
'''
https://pypi.org/project/pyinstaller/
https://pyinstaller.org/en/stable/
https://pyinstaller.org/en/stable/usage.html
https://www.pythonguis.com/tutorials/packaging-pyside6-applications-windows-pyinstaller-installforge/

PyInstaller: utilizado para empacotar a aplicação, gerando um executável.
Durante o processo, ele gera as pastas build, dist e um arquivo .spec
- build: onde fica armazenado os arquivos temporários e cache para facilitar o próximo empacotamento/executável
- dist: onde fica os arquivos executáveis gerados
- arquivo .spec: arquivo com as instruções de como foi feito o empacotamento, podendo ser utilizado novamente no próximo empacotamento,
    para gerar as mesmas instruções

# instalar o módulo
pip install pyinstaller

# comando usado para empacotar essa calculadora (pode ser com ou sem o sinal de igual)
pyinstaller --name="Calculadora" --noconfirm --onefile --noconsole --clean --add-data="aula246-calculadora/files/:files/" --icon="aula246-calculadora/files/icon_calc.png" aula246-calculadora/main.py
pyinstaller --name "Calculadora" --noconfirm --onefile --noconsole --clean --add-data "aula246-calculadora/files/:files/" --icon "aula246-calculadora/files/icon_calc.png" aula246-calculadora/main.py

# argumentos:
--name: nome do arquivo final (Não precisa colocar .exe no Windows, ou .deb no Debian/Ubuntu, etc.)
--noconfirm: executa o empacotamento direto sem pedir para confirmar opções
--onefile: cria todo o empacotamente em um único arquivo. Enquanto o --onedir cria todo o empacotamento em uma pasta
--noconsole ou --windowed: o executável abrirá sem console, somente com a janela gráfica. Enquanto o --console ou --nowindowed abririam
    pela console, para depois chamarem a janela.
--clean: limpa os arquivos temporários e cache antes de começar o empacotamente, para efetuar um empacotamento limpo
--add-data: adicionar arquivos ou pastas no empacotamento. Com a sintaxe:
    ORIGEM:DESTINO (Linux / MAC)
    ORIGEM;DESTINO (Windows)
    a ORIGEM seria o arquivo ou pasta que deseja adicionar, e o DESTINO seria o diretório dentro do empacotamento. Caso o diretório seja
        o mesmo do main.py, poderá colocar um ponto .
    Exemplo 1: um arquivo "exemplo.png" que está na raíz do projeto, no mesmo diretório do main.py, o comando ficaria:
        --add-data="exemplo.png:."
        em resumo, o destino do arquivo dentro do empacotamento, será na raíz, junto com main.py
    Exemplo 2: uma pasta "exemplo" que está na raíz do projeto, e o main.py está no mesmo diretório da pasta, mas fora dela, o comando ficaria:
        --add-data="exemplo/:exemplo/"
        em resumo, o destino da pasta dentro do empacotamento, será na raíz junto com main,py, e todo o conteúdo da pasta continuará dentro da pasta
    lembrando que, no Windows, ao invés de : seria ;
--icon: adicionar arquivo com o ícone da aplicação (é necessário ter o módulo pillow instalado na venv - https://pypi.org/project/pillow/)
aula246-calculadora/main.py: arquivo .py de onde será gerado o executável, normalmente o main.py

# comando usado para empacotar essa calculadora, modificando o caminho do build, dist e .spec
pyinstaller --name="Calculadora" --noconfirm --onefile --noconsole --clean --distpath="modelos_exemplos/dist" --workpath="modelos_exemplos/build" --specpath="modelos_exemplos/" --add-data="../aula246-calculadora/files/:files/" --icon="../aula246-calculadora/files/icon_calc.png" aula246-calculadora/main.py

# argumentos:
--distpath: caminho para criar a pasta e salvar o empacotamento. Quando não alterado, o padrão é ./dist
--workpath: caminho para criar a pasta com os arquivos temporários e cache. Quando não alterado, o padrão é ./build
--specpath: caminho para salvar o arquivo .spec com as instruções para o empacotamento. Quando não alterado, o padrão é o diretório atual no terminal
    OBS: os caminhos do --distpath, --workpath, --specpath e o main.py, são do ponto de vista do diretório atual no terminal (pwd).
        Já os caminhos do --add-data e --icon, são do ponto de vista do diretório do arquivo --specpath
        Ou seja, se alterar o caminho do --specpath, provavelmente será necessário alterar os --add-data e --icon

# comando usado para empacotar essa calculadora, utilizando o arquivo .spec no diretório padrão
pyinstaller Calculadora.spec

# comando usado para empacotar essa calculadora, utilizando o arquivo .spec no diretório configurado manualmente anteriormente
pyinstaller modelos_exemplos/Calculadora.spec


# modelos de arquivo para executar o pyinstaller com os argumentos, sem digitar no terminal, para evitar comandos muitos longos

- Shell Script (Linux):

pyinstaller --name="Calculadora" --noconfirm \
    --onefile --noconsole --clean \
    --add-data="aula246-calculadora/files/:files/" \
    --icon="aula246-calculadora/files/icon_calc.png" \
    aula246-calculadora/main.py

- BAT (Windows):

pyinstaller --name="Calculadora" --noconfirm ^
    --onefile --noconsole --clean ^
    --add-data="aula246-calculadora/files/;files/" ^
    --icon="aula246-calculadora/files/icon_calc.png" ^
    aula246-calculadora/main.py

'''
