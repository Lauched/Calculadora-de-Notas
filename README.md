# Calculadora de Notas em Python

Programa de terminal que calcula a média de um aluno e informa se ele foi aprovado, ficou de recuperação ou foi reprovado.

## Como executar

Com o Python 3 instalado, abra o terminal na pasta do projeto e execute o comando abaixo. O programa não usa bibliotecas externas.

```bash
python "Calculadora de Notas.py"
```

Se o comando do Python 3 no seu sistema for `python3`, use `python3 "Calculadora de Notas.py"`.

## Como usar

1. Digite o nome e o RA do aluno.
2. Escolha a etapa e informe o ano. O Ensino Fundamental aceita do 1º ao 9º ano e o Ensino Médio aceita do 1º ao 3º ano.
3. Escolha a matéria pelo número que aparece no menu.
4. Digite a primeira e a segunda nota do aluno, seguidas das notas de trabalho, atividades e participação. Cada nota deve estar entre 0 e 10. Você pode digitar `7,5` ou `7.5`.

## Como a média é calculada

O programa soma as cinco notas e divide o total por 5. Com as notas `7,5`, `8`, `9`, `6` e `7`, por exemplo, a média é 7,50 e o aluno é aprovado.

| Média | Resultado |
| --- | --- |
| 6 ou mais | Aprovado |
| A partir de 5 e abaixo de 6 | Recuperação |
| Abaixo de 5 | Reprovado |
