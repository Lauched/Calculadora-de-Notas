
# CALCULADORA DE NOTAS ESCOLARES

print("+--------------------------------+")
print("|     CALCULADORA DE NOTAS       |")
print("+--------------------------------+")


# FUNÇÃO PARA VALIDAR TEXTOS

def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("CAMPO INVÁLIDO! NÃO DEIXE EM BRANCO.")


# FUNÇÃO PARA VALIDAR NÚMEROS INTEIROS

def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            numero = int(input(mensagem))

            if minimo <= numero <= maximo:
                return numero

        except ValueError:
            pass

        print(f"VALOR INVÁLIDO! DIGITE UM NÚMERO ENTRE {minimo} E {maximo}.")


# FUNÇÃO PARA VALIDAR NOTAS

def ler_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem).replace(",", "."))

            if 0 <= nota <= 10:
                return nota

        except ValueError:
            pass

        print("NOTA INVÁLIDA! DIGITE UM NÚMERO ENTRE 0 E 10.")


# IDENTIFICAÇÃO DO ALUNO

aluno = ler_texto("DIGITE O NOME DO ALUNO: ")
ra = ler_texto("DIGITE O RA DO ALUNO: ")


# ETAPAS DE ENSINO

print("\n--- ETAPAS DE ENSINO ---")
print("1 - Ensino Fundamental")
print("2 - Ensino Médio")

serie_escolar = ler_inteiro(
    "DIGITE A ETAPA DE ENSINO: ", 1, 2
)

if serie_escolar == 1:
    etapa_ensino = "Ensino Fundamental"
    limite_serie = 9
else:
    etapa_ensino = "Ensino Médio"
    limite_serie = 3


# ESCOLHA DA SÉRIE

serie = ler_inteiro(
    f"DIGITE A SÉRIE DO ALUNO (1 A {limite_serie}): ",
    1,
    limite_serie
)


# MATÉRIAS ESCOLARES

MATERIAS = [
    "Língua Portuguesa",
    "Matemática",
    "Literatura",
    "Ciências",
    "Física",
    "Química",
    "Biologia",
    "História",
    "Geografia",
    "Filosofia",
    "Língua Inglesa",
    "Sociologia",
    "Educação Física",
    "Arte"
]

print("\n--- MATÉRIAS ESCOLARES ---")

for numero, materia in enumerate(MATERIAS, 1):
    print(f"{numero} - {materia}")

materia = ler_inteiro(
    "DIGITE O NÚMERO DA MATÉRIA: ",
    1,
    len(MATERIAS)
)

materia_escolhida = MATERIAS[materia - 1]


# LEITURA DAS NOTAS

print("\n--- NOTAS DO ALUNO ---")

nota_01 = ler_nota("DIGITE A PRIMEIRA NOTA: ")
nota_02 = ler_nota("DIGITE A SEGUNDA NOTA: ")
nota_trabalho = ler_nota("DIGITE A NOTA DO TRABALHO: ")
nota_atividades = ler_nota("DIGITE A NOTA DAS ATIVIDADES: ")
nota_participacao = ler_nota("DIGITE A NOTA DE PARTICIPAÇÃO: ")


# CÁLCULO DA MÉDIA

notas = [
    nota_01,
    nota_02,
    nota_trabalho,
    nota_atividades,
    nota_participacao
]

resultado = sum(notas) / len(notas)


# SITUAÇÃO DO ALUNO

if resultado >= 6:
    situacao = "APROVADO"

elif resultado >= 5:
    situacao = "RECUPERAÇÃO"

else:
    situacao = "REPROVADO"


# BOLETIM ESCOLAR

print("\n+--------------------------------+")
print("|       BOLETIM ESCOLAR          |")
print("+--------------------------------+")

print(f"ALUNO: {aluno}")
print(f"RA: {ra}")
print(f"ENSINO: {etapa_ensino}")
print(f"SÉRIE: {serie}º")
print(f"MATÉRIA: {materia_escolhida}")

print("\n--- DESEMPENHO ESCOLAR ---")

print(f"PRIMEIRA NOTA: {nota_01:.2f}")
print(f"SEGUNDA NOTA: {nota_02:.2f}")
print(f"TRABALHO: {nota_trabalho:.2f}")
print(f"ATIVIDADES: {nota_atividades:.2f}")
print(f"PARTICIPAÇÃO: {nota_participacao:.2f}")

print("----------------------------------")
print(f"MÉDIA FINAL: {resultado:.2f}")
print(f"SITUAÇÃO: {situacao}")
print("----------------------------------")
