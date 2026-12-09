# Documentação do Projeto - Jorge & Telemóveis

---

# 1. Identificação dos Requisitos Funcionais

A tabela seguinte descreve os requisitos funcionais (RF) implementados na aplicação **Jorge & Telemóveis**, garantindo o cumprimento integral dos objetivos definidos para o sistema de gestão de reparações.

| ID | Requisito | Descrição Detalhada | Ficheiro(s) Associado(s) |
| :--- | :--- | :--- | :--- |
| **RF01** | **Persistência e Inicialização da BD** | Ao arrancar, o sistema verifica se o ficheiro `telemoveis.db` existe; caso contrário, cria-o automaticamente com a tabela `telemoveis` e todas as suas restrições (`NOT NULL`, `PRIMARY KEY`, `AUTOINCREMENT`). | `config.py`, `database/tabela.py` |
| **RF02** | **Menu Principal Interativo** | Apresentar um menu numérico simples em ciclo contínuo com 6 opções (Inserir, Listar, Apagar, Alterar, Exportar e Sair). | `main.py` |
| **RF03** | **Inserção de Registos** | Permitir registar uma nova reparação recolhendo nome, email, telefone, marca, modelo, preço e avaria. O sistema gera automaticamente o `id`, a data/hora (`datacriacao`) e o código de ticket (`TCK-XXXX`). | `operacoes/inserir.py`, `database/tabela.py` |
| **RF04** | **Consulta e Listagem** | Permitir consultar e visualizar no terminal todos os registos de telemóveis guardados na base de dados. | `operacoes/listar.py` |
| **RF05** | **Alteração de Registos** | Permitir editar os dados de um registo existente, identificando-o através do respetivo `id`. | `operacoes/alterar.py` |
| **RF06** | **Eliminação de Registos** | Permitir remover definitivamente um registo da base de dados através da indicação do seu `id`. | `operacoes/apagar.py` |
| **RF07** | **Validação de Dados** | Impedir a gravação de campos obrigatórios vazios, validar o formato de email através de expressões regulares (`regex`) e garantir que telefones, preços e IDs são valores numéricos válidos. | `validacoes/validacoes.py` |
| **RF08** | **Geração de Relatórios (CSV e PDF)** | Ler todos os registos da base de dados e exportá-los simultaneamente para um ficheiro `telemoveis.csv` e para um relatório formatado em tabela no ficheiro `telemoveis.pdf` (com quebra automática de texto e contagem total). | `exportacao/exportar.py` |
| **RF09** | **Tratamento de Erros e Feedback** | Exibir mensagens informativas claras sempre que o utilizador introduz uma opção inválida no menu ou um dado num formato incorreto, evitando a interrupção abrupta do programa. | `main.py`, `validacoes/validacoes.py` |

---

# 2. Identificação dos Principais Casos de Uso

## Ator Principal
* **Funcionário / Técnico da Loja:** Utilizador responsável por atender os clientes, registar equipamentos para reparação, atualizar estados/dados e gerar relatórios da loja *Jorge & Telemóveis*.

## Diagrama de Casos de Uso (PlantUML)

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Funcionário da Loja" as User

rectangle "Sistema Registo de Telemóveis" {
  usecase "UC01 - Inserir Telemóvel" as UC1
  usecase "UC02 - Listar Telemóveis" as UC2
  usecase "UC03 - Alterar Registo" as UC3
  usecase "UC04 - Apagar Registo" as UC4
  usecase "UC05 - Exportar Relatório (CSV/PDF)" as UC5
  usecase "Validar Dados de Entrada" as VAL
}

User --> UC1
User --> UC2
User --> UC3
User --> UC4
User --> UC5

UC1 ..> VAL : <<include>>
UC3 ..> VAL : <<include>>
UC4 ..> VAL : <<include>>
@enduml
```

## Descrição Detalhada dos Casos de Uso

### UC01 – Inserir Telemóvel
* **Ator:** Funcionário da Loja.
* **Pré-condições:** A aplicação está em execução no menu principal.
* **Fluxo Principal:**
  1. O utilizador seleciona a opção `1` no menu.
  2. O sistema solicita sequencialmente: nome do cliente, email, número de telefone, marca, modelo, preço e descrição da avaria.
  3. O sistema valida cada campo introduzido.
  4. O sistema insere o registo na tabela `telemoveis` e gera automaticamente o `codigo_ticket` (ex: `TCK-0001`).
  5. O sistema apresenta mensagem de sucesso e regressa ao menu principal.
* **Fluxo Alternativo (Dados Inválidos):** Se o utilizador deixar um campo vazio, escrever letras no telefone/preço ou inserir um email sem `@`, o sistema apresenta uma mensagem de erro específica e volta a pedir o mesmo campo até ser válido.

### UC02 – Listar Telemóveis
* **Ator:** Funcionário da Loja.
* **Pré-condições:** A aplicação está em execução no menu principal.
* **Fluxo Principal:**
  1. O utilizador seleciona a opção `2` no menu.
  2. O sistema consulta todos os registos existentes na base de dados `telemoveis.db`.
  3. O sistema apresenta a lista dos equipamentos registados no ecrã.
* **Fluxo Alternativo (Sem Registos):** Caso a tabela esteja vazia, o sistema informa que não existem telemóveis registados.

### UC03 – Alterar Registo
* **Ator:** Funcionário da Loja.
* **Pré-condições:** Existir pelo menos um registo na base de dados.
* **Fluxo Principal:**
  1. O utilizador seleciona a opção `4` no menu.
  2. O sistema pede o `ID` do registo a alterar (validado como número inteiro positivo).
  3. O utilizador introduz os novos dados para o registo selecionado.
  4. O sistema atualiza o registo na base de dados e confirma a operação.
* **Fluxo Alternativo (ID Inválido ou Inexistente):** Se o `ID` não for um número inteiro positivo, o sistema pede novamente; se não existir na base de dados, informa o utilizador.

### UC04 – Apagar Registo
* **Ator:** Funcionário da Loja.
* **Pré-condições:** Existir pelo menos um registo na base de dados.
* **Fluxo Principal:**
  1. O utilizador seleciona a opção `3` no menu.
  2. O sistema pede o `ID` do telemóvel a eliminar.
  3. O sistema remove o registo correspondente da base de dados e apresenta mensagem de confirmação.
* **Fluxo Alternativo (ID Inexistente):** Caso o `ID` indicado não exista, o sistema notifica o utilizador sem comprometer os restantes dados.

### UC05 – Exportar para CSV/PDF
* **Ator:** Funcionário da Loja.
* **Pré-condições:** A aplicação está em execução no menu principal.
* **Fluxo Principal:**
  1. O utilizador seleciona a opção `5` no menu.
  2. O sistema lê a tabela `telemoveis` através da biblioteca `pandas`.
  3. O sistema gera o ficheiro `telemoveis.csv` e desenha uma tabela paginada no ficheiro `telemoveis.pdf` através da biblioteca `fpdf`.
  4. O sistema exibe a mensagem `"Dados exportados para telemoveis.csv e telemoveis.pdf."`.

---

# 3. Evidências dos Testes Realizados

Para garantir a qualidade e estabilidade da aplicação **Jorge & Telemóveis**, foram realizados testes funcionais manuais e uma suíte de 11 testes unitários automatizados (`unittest`), validando o comportamento do sistema perante operações normais, restrições de base de dados e entradas inválidas.

## 3.1. Tabela de Casos de Teste Funcionais

| ID Teste | Objetivo do Teste (Critério 3.3) | Dados de Entrada | Resultado Esperado | Resultado Obtido | Estado | 
| :--- | :--- | :--- | :--- | :--- | :--- | 
| **CT01** | **Validação de menu (Tratamento de erros)** | Opção `99` ou `"abc"` no menu principal | Exibir `"Opção inválida."` e voltar a mostrar o menu sem fechar. | Mensagem exibida corretamente e menu recarregado. | **Passou** | 
| **CT02** | **Inserção e Persistência de Dados** | Nome: `João Silva`, Email: `joao@email.pt`, Tel: `912345678`, Marca: `Apple`, Modelo: `iPhone 13`, Preço: `150.00`, Avaria: `Ecrã partido` | Guardar na BD `telemoveis.db`, gerar ticket `TCK-0001` e manter dados após reiniciar o programa. | Registo guardado e recuperado com sucesso após reiniciar a aplicação. | **Passou** | 
| **CT03** | **Tratamento de dados inválidos (Campo obrigatório)** | Marca: `""` (Enter vazio) | Rejeitar entrada e exibir `"Este campo é obrigatório. Tente novamente."`. | Bloqueou o avanço e solicitou novamente o campo. | **Passou** | 
| **CT04** | **Tratamento de dados inválidos (Email)** | Email: `email-sem-arroba` ou `user@dominio` | Rejeitar entrada e exibir `"Introduza um email válido. Tente novamente."`. | Rejeitou os emails inválidos e pediu nova introdução. | **Passou** | 
| **CT05** | **Tratamento de dados inválidos (Telefone / ID)** | Telefone: `"nove"`, `0` ou `-912345678` | Rejeitar entrada e exibir `"Introduza um número de telefone inteiro e válido. Tente novamente."`. | Erro apanhado pelo bloco `try/except`, mantendo o programa ativo. | **Passou** | 
| **CT06** | **Alteração de Registo** | Opção `4` -> ID `1` -> Novo Preço: `110.00` | Atualizar o preço e descrição do registo com ID 1 na base de dados. | Valor atualizado e confirmado na listagem (opção `2`). | **Passou** | 
| **CT07** | **Eliminação de Registo** | Opção `3` -> ID `1` | Remover o registo com ID 1 da tabela `telemoveis`. | Registo eliminado e ausente nas consultas seguintes. | **Passou** | 
| **CT08** | **Exportação e Quebra de Texto (Situações variadas)** | Opção `5` com uma avaria de texto longo (+100 caracteres) | Gerar `telemoveis.csv` e `telemoveis.pdf` com quebra de linha automática dentro da célula sem sobrepor texto. | Ficheiros gerados com formatação legível e total de registos no rodapé. | **Passou** | 

## 3.2. Evidência dos Testes Unitários Automatizados (`test.py`)

Foi executada a suíte de testes automatizados com o módulo `unittest` do Python para validar isoladamente as 5 funções de validação (`validacoes.py`), a integridade e operações CRUD da base de dados (`tabela.py`), a exportação (`exportar.py`) e o ciclo do menu (`main.py`):

```text
$ python Registo-de-Telemoveis/test.py
test_alterar_registo_existente (__main__.TestBaseDados) ... ok
test_apagar_registo_existente (__main__.TestBaseDados) ... ok
test_inserir_e_gerar_ticket_automatico (__main__.TestBaseDados) ... ok
test_restricao_not_null_impede_campos_nulos (__main__.TestBaseDados) ... ok
test_exportar_csv_e_pdf_com_descricao_longa (__main__.TestExportacaoEMenu) ... ok
test_menu_opcao_invalida_e_encerrar (__main__.TestExportacaoEMenu) ... ok
test_pedir_email_invalido_e_valido (__main__.TestValidacoes) ... ok
test_pedir_id_invalido_e_valido (__main__.TestValidacoes) ... ok
test_pedir_numero_invalido_e_valido (__main__.TestValidacoes) ... ok
test_pedir_telefone_invalido_e_valido (__main__.TestValidacoes) ... ok
test_pedir_texto_vazio_e_valido (__main__.TestValidacoes) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.045s

OK
```

## 3.3. Cobertura dos Critérios de Avaliação (Ponto 3.3)

* **As operações funcionam corretamente e os dados são guardados e recuperados:** Validado pelos testes `test_inserir_e_gerar_ticket_automatico`, `test_alterar_registo_existente` e `test_apagar_registo_existente`, que executam operações reais sobre a estrutura SQLite criada por `criartabela()`.
* **Os dados inválidos são tratados e as mensagens de erro apresentadas adequadamente:** Validado pelos 5 testes da classe `TestValidacoes` e por `test_restricao_not_null_impede_campos_nulos`, confirmando que entradas vazias, formatos de email incorretos e valores não numéricos ou negativos disparam as mensagens de erro exatas sem interromper a execução.
* **A aplicação responde corretamente a diferentes situações de utilização:** Validado pelos testes `test_exportar_csv_e_pdf_com_descricao_longa` (geração real de ficheiros CSV e PDF com texto extenso) e `test_menu_opcao_invalida_e_encerrar`.