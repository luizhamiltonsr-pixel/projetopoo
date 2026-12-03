# Gestor de Academia

Trabalho de Programação Orientada a Objetos, professor(a) _nome_.

Integrantes: Luiz Hamilton sOuza Rodrigues e Keven dos Santos

## Sobre o projeto

Fizemos um sistema para controlar uma academia pelo terminal, em Python. Com ele dá para cadastrar os alunos, escolher o plano de cada um (mensal ou anual), marcar a presença do dia e ver quais matrículas já venceram ou estão perto de vencer.

A ideia veio de academias pequenas que ainda controlam tudo em caderno ou planilha e acabam perdendo o prazo de cobrança.

## Como funciona

Os alunos ficam salvos em um arquivo CSV (`dados/alunos.csv`), que o programa cria sozinho quando o primeiro aluno é cadastrado. Escolhemos CSV porque é simples e dá para abrir no Excel para conferir.

Não usamos nenhuma biblioteca de fora, só as que já vêm com o Python: `csv`, `os` e `datetime`.

O código está separado em três partes:

- `src/models`: as classes (Plano, PlanoMensal, PlanoAnual, Aluno e Alerta)
- `src/services`: o Gerenciador, que guarda a lista de alunos e salva no CSV
- `src/main.py`: o menu que o usuário vê

Nas classes, os atributos são privados e a gente acessa por métodos `get`. Os dois tipos de plano herdam da classe Plano, e o plano anual reescreve o cálculo do valor total porque tem 20% de desconto.

## Como rodar

Precisa ter o Python 3 instalado. Na pasta do projeto, no terminal:

```
python src/main.py
```

No Mac ou Linux pode ser `python3 src/main.py`.

## Diagrama de classes

![Diagrama de classes](docs/Diagrama.png)

## Relatório

O relatório completo está em [docs/relatorio.md](docs/relatorio.md).
