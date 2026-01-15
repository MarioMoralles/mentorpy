# MentorPy

MentorPy é um sistema educacional desenvolvido em Python para **análise pedagógica de código**, com foco em ajudar estudantes a evoluírem em boas práticas, organização e clareza de programação.

Diferente de corretores automáticos tradicionais, o MentorPy utiliza **análise estrutural (AST)** e regras pedagógicas para gerar feedback interpretável, claro e didático.


## Objetivo do Projeto

- Auxiliar estudantes iniciantes e intermediários a entenderem **como melhorar seu código**
- Fornecer feedback estruturado, não apenas erros
- Servir como ferramenta de apoio para professores e instrutores de programação
- Explorar análise estática de código em Python


## Como o MentorPy Funciona

1. O código Python é carregado e analisado estruturalmente via AST
2. Métricas simples são coletadas (quantidade de funções, tamanho das funções)
3. Regras pedagógicas são aplicadas
4. Um relatório educacional é gerado no terminal


##  Tecnologias Utilizadas

- Python 3.10+
- AST (biblioteca nativa do Python)
- Rich (interface de terminal)
- Arquitetura modular por responsabilidades


## Como Executar

```bash
# ativar ambiente virtual
venv\Scripts\activate

# executar análise
python src/main.py examples/aluno_exemplo.py
