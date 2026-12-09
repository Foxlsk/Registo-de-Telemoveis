# Registo de Telemóveis (Jorge & Telemóveis)

## 1. Identificação do Projeto
* **Projeto:** Sistema de Gestão para Loja de Reparações de Telemóveis
* **Autor(es):** Dinis Nogueira (n.º 02) e Luis Muxinda (n.º 05)
* **Turma:** [A tua turma]

## 2. Descrição e Objetivo da Aplicação
Esta aplicação foi desenvolvida em Python para gerir os serviços de uma loja de reparações de telemóveis ("Jorge & Telemóveis"). O objetivo principal é abandonar os registos em papel, permitindo à loja guardar, consultar, alterar e eliminar informações sobre clientes e os respetivos equipamentos avariados. Além disso, o sistema gera automaticamente números de ticket para cada reparação e permite exportar relatórios.

## 3. Requisitos Necessários para Executar a Aplicação
* Python 3.x instalado no sistema.
* Bibliotecas padrão do Python: `sqlite3`, `os`, `shutil`, `re`, `pathlib`, `unittest`.
* Bibliotecas externas necessárias:
  * `pandas` (para processamento de dados)
  * `fpdf` (para geração do relatório em PDF)

## 4. Instruções de Instalação e Execução
1. Clona ou extrai a pasta do projeto para o teu computador.
2. Abre a linha de comandos (Terminal ou CMD) na pasta raiz do projeto (`Registo-de-Telemoveis`).
3. Instala as dependências externas executando o comando:
   `python -m pip install pandas fpdf`
4. Executa a aplicação com o comando:
   `python main.py` (ou `python3 main.py`)
5. (Opcional) Para correr os testes automatizados da aplicação, executa:
   `python test.py`

## 5. Manual de Utilização
Ao iniciar a aplicação, é criada automaticamente a base de dados (se não existir) e é apresentado o menu principal. O utilizador deve digitar o número da opção pretendida (1 a 6) e premir Enter:
* **1. Inserir Telemovel:** Pede os dados do cliente e da avaria passo a passo.
* **2. Listar Telemovel:** Mostra no ecrã todos os registos de reparações guardados.
* **3. Apagar Telemovel:** Pede o ID de um registo para o eliminar do sistema.
* **4. Alterar Telemovel:** Pede o ID do registo que se pretende editar e permite atualizar os dados.
* **5. Exportar para CSV/PDF:** Gera instantaneamente um ficheiro `.csv` e um documento `.pdf` com a tabela completa das reparações.
* **6. Sair:** Encerra a aplicação.

## 6. Descrição dos Principais Ficheiros, Pastas e Funções
* `main.py`: Ponto de entrada do programa. Contém a função `menu()` que gere a navegação.
* `config.py`: Define o caminho absoluto para o ficheiro da base de dados (`DB_PATH`).
* `test.py`: Contém a suíte de testes unitários automatizados (`unittest`).
* `docs/`: Pasta que contém a documentação detalhada (Requisitos, Casos de Uso e Evidências de Testes).
* `database/tabela.py`: Contém a função `criartabela()` que estabelece a ligação SQLite e cria a estrutura inicial da base de dados.
* `validacoes/validacoes.py`: Módulo central de segurança. Contém funções que garantem que o programa não avança nem vai abaixo se o utilizador inserir dados incorretos.
* `exportacao/exportar.py`: Contém a função `exportar_para_csvpdf()` que lê a BD e desenha uma tabela formatada em PDF usando FPDF.
* `operacoes/`: Pasta que divide a lógica de Inserir, Listar, Apagar e Alterar em ficheiros `.py` independentes.

## 7. Estrutura da Base de Dados
O sistema utiliza o ficheiro local `telemoveis.db` (SQLite). A tabela `telemoveis` é composta por 10 colunas:
* `id`: (INTEGER) Chave primária com autoincremento.
* `codigo_ticket`: (TEXT) Gerado automaticamente (ex: TCK-0001).
* `datacriacao`: (DATETIME) Preenchido automaticamente com a data e hora do registo.
* `nomecliente`: (TEXT) Nome do dono do equipamento.
* `email`: (TEXT) Email de contacto validado.
* `ntelefone`: (REAL) Número de telemóvel do cliente.
* `marca`: (TEXT) Marca do telemóvel.
* `modelo`: (TEXT) Modelo exato do telemóvel.
* `preco`: (TEXT) Orçamento ou valor da reparação.
* `avaria`: (TEXT) Descrição do problema do equipamento.

## 8. Exemplos de Utilização
* **Registar uma reparação:** O funcionário escolhe a opção 1, digita o nome do cliente "João Silva", o email "joao@email.pt" e o telemóvel "912345678". De seguida indica a marca "Apple", modelo "iPhone 13", preço "150.00" e avaria "Ecrã partido". O sistema guarda e atribui logo um ticket (ex: TCK-0005).
* **Gerar um relatório ao fim do dia:** O gestor da loja escolhe a opção 5 no menu principal. O programa não pede mais dados, lê a tabela completa e cria na pasta o ficheiro `telemoveis.pdf` formatado com todos os equipamentos atualmente na loja.

## 9. Problemas Encontrados e Respetivas Soluções
* **Problema:** O programa ia abaixo quando se pedia o número de telefone ou o ID, e o utilizador digitava acidentalmente letras.
* **Solução:** Foi criado o módulo `validacoes.py` com blocos `try/except ValueError`. Assim, a aplicação apenas avisa "Introduza um número inteiro válido" sem bloquear.
* **Problema:** Textos longos na coluna "avaria" sobrepunham-se na exportação do ficheiro PDF.
* **Solução:** No ficheiro `exportar.py` foi implementada uma função interna `dividir_texto()` que quebra as palavras em várias linhas automaticamente dentro da célula desenhada.
* **Problema:** Erro de `ModuleNotFoundError` ao tentar exportar o PDF (falta da biblioteca `fpdf`).
* **Solução:** Adicionado o passo de instalação (`pip install pandas fpdf`) nas instruções do README e uso de ambientes virtuais (`.venv`).