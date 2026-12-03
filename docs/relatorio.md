# Gestor de Academia

Disciplina: Programação Orientada a Objetos (2º semestre)
Professor(a): _nome_
Integrantes: _Nome 1, Nome 2, Nome 3_

## 1. Descrição

O Gestor de Academia é um programa feito em Python que roda no terminal. Ele serve para controlar os alunos de uma academia: dá para cadastrar e remover alunos, escolher o plano de cada um (mensal ou anual), marcar a presença do dia e ver quem está com a matrícula vencida ou perto de vencer.

Quando o programa abre, aparece um menu com números. O usuário digita o número da opção que quer e o programa pede as informações que faltam.

## 2. Bases de dados

Não usamos banco de dados. Os dados dos alunos ficam salvos em um arquivo CSV chamado `alunos.csv`, dentro da pasta `dados`. O próprio programa cria esse arquivo na primeira vez que alguém é cadastrado.

Cada linha do arquivo é um aluno e tem estas colunas: nome, email, plano, data da matrícula e as datas de presença (separadas por `;`).

## 3. Justificativa

Escolhemos esse tema porque muitas academias pequenas ainda anotam tudo em caderno ou planilha, e isso faz o dono perder o prazo de cobrança ou esquecer quem deixou de ir. Um programa simples já ajuda a organizar isso.

Também escolhemos porque o tema combina bem com o que estamos aprendendo em POO. Dá para separar bem as classes (aluno, plano, alerta), usar herança nos planos e ter uma classe que cuida da lista de alunos.

Usamos o CSV por ser mais fácil que um banco de dados e porque dá para abrir no Excel e conferir se está salvando certo.

## 4. Bibliotecas

Só usamos bibliotecas que já vêm com o Python, então não precisa instalar nada:

- `csv`: para ler e gravar o arquivo `alunos.csv`
- `os`: para criar a pasta `dados` e ver se o arquivo já existe
- `datetime`: para trabalhar com as datas de matrícula, presença e vencimento

## 5. Diagrama de classes

![Diagrama de classes](Diagrama.png)

O programa tem 6 classes:

- **Plano**: classe base, com nome, valor mensal e duração em meses.
- **PlanoMensal**: herda de Plano. É o plano de 1 mês.
- **PlanoAnual**: herda de Plano. É o plano de 12 meses e dá 20% de desconto. Ela reescreve o método `valor_total()`, que é onde aparece o polimorfismo.
- **Aluno**: guarda os dados do aluno e as presenças. Também calcula a data de vencimento e quantos dias faltam.
- **Alerta**: guarda o aviso de um aluno com matrícula vencida ou perto de vencer.
- **Gerenciador**: guarda a lista de alunos, faz o cadastro, a remoção e o registro de presença, gera os alertas e salva tudo no CSV.

Em todas as classes os atributos são privados (com `__` na frente) e só são acessados pelos métodos `get`, que é o encapsulamento.

## 6. Como o projeto está organizado

```
docs/        relatório, diagrama e evidências
src/
  main.py    o menu do programa
  models/    as classes (Plano, Aluno, Alerta...)
  services/  o Gerenciador
```

Para rodar, basta ter o Python 3 e digitar na pasta do projeto:

```
python src/main.py
```

## 7. Distribuição de tarefas

| Integrante | O que fez |
|---|---|
| _Nome 1_ | Classes dos planos (Plano, PlanoMensal e PlanoAnual) |
| _Nome 2_ | Classes Aluno e Alerta |
| _Nome 3_ | Gerenciador e salvamento no CSV |
| _Nome 4_ | Menu (main.py), diagrama e relatório |

## 8. Evidências

Os prints do programa funcionando estão na pasta `docs/evidencias`:

- `menu.png`: o menu do programa
- `cadastro.png`: cadastro de um aluno
- `alertas.png`: alertas de vencimento (opção 5 do menu)
- `csv.png`: o arquivo `alunos.csv` com os dados salvos
- `commits.png`: a divisão de commits entre os integrantes no GitHub
