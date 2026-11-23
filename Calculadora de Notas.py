# IDENTIFICAÇÃO DO ALUNO

ALUNO = input("DIGITE O NOME DO ALUNO:\n")
RA = input("DIGITE O RA DO ALUNO:\n")


print("\nETAPAS DE ENSINO")
print("1 - Ensino Fundamental")
print("2 - Ensino Médio") 

SERIE_ESCOLAR = input("DIGITE A ETAPA DE ENSINO: ")

# REPETIR SE A ETAPA FOR INVÁLIDA

while SERIE_ESCOLAR != "1" and SERIE_ESCOLAR != "2":
    print("ETAPA INVÁLIDA! DIGITE NUMERO 1 OU NUMERO 2.")
    SERIE_ESCOLAR = input("DIGITE A ETAPA DE ENSINO NOVAMENTE: ")

if SERIE_ESCOLAR == "1":
    ETAPA_ENSINO = "Ensino Fundamental"
    LIMITE_SERIE = 9
else:
    ETAPA_ENSINO = "Ensino Médio"
    LIMITE_SERIE = 3

SERIES_VALIDAS = [str(numero) for numero in range(1, LIMITE_SERIE + 1)]
SERIE = input(f"DIGITE A SÉRIE DO ALUNO (1 A {LIMITE_SERIE}):\n").strip()

while SERIE not in SERIES_VALIDAS:
    print(f"SÉRIE INVÁLIDA! DIGITE UM NÚMERO ENTRE 1 E {LIMITE_SERIE}.")
    SERIE = input("DIGITE A SÉRIE DO ALUNO NOVAMENTE:\n").strip()


# MATÉRIAS ESCOLARES

MATERIAS = [
    "Língua Portuguesa",
    "Literatura",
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

print("\nESCOLHA A MATÉRIA ESCOLAR")

for numero, materia in enumerate(MATERIAS, 1):
    print(f"{numero} - {materia}")

MATERIA = int(input("DIGITE O NÚMERO DA MATÉRIA DO ALUNO:\n"))

# REPETIR SE A MATÉRIA FOR INVÁLIDA

while MATERIA < 1 or MATERIA > len(MATERIAS):
    print("MATÉRIA INVÁLIDA! ESCOLHA UM NÚMERO ENTRE 1 E 12.")
    MATERIA = int(input("DIGITE O NÚMERO DA MATÉRIA NOVAMENTE:\n"))

# PEGAR O NOME DA MATÉRIA
MATERIA_ESCOLHIDA = MATERIAS[MATERIA - 1]

# LEITURA E VALIDAÇÃO DAS NOTAS

def ler_nota(mensagem):
    while True:
        texto = input(mensagem)
        try:
            nota = float(texto.replace(",", "."))
        except ValueError:
            print("NOTA INVÁLIDA! DIGITE UM NÚMERO ENTRE 0 E 10.")
            continue

        if 0 <= nota <= 10:
            return nota

        print("NOTA INVÁLIDA! A NOTA DEVE ESTAR ENTRE 0 E 10.")


NOTA01 = ler_nota("DIGITE A PRIMEIRA NOTA DO ALUNO:\n")
NOTA02 = ler_nota("DIGITE A SEGUNDA NOTA DO ALUNO:\n")
NOTA_TRABALHO = ler_nota("DIGITE A NOTA DE TRABALHO:\n")
NOTA_ATIVIDADES = ler_nota("DIGITE A NOTA DE ATIVIDADES:\n")
NOTA_PARTICIPACAO = ler_nota("DIGITE A NOTA DE PARTICIPAÇÃO:\n")

# RESULTADO
RESULTADO = (NOTA01 + NOTA02 + NOTA_TRABALHO + NOTA_ATIVIDADES + NOTA_PARTICIPACAO) / 5


# RESULTADO FINAL
print("\n--- RESULTADO FINAL ---")
print(f"ALUNO: {ALUNO}")
print(f"RA: {RA}")
print(f"SÉRIE: {SERIE}º DO {ETAPA_ENSINO}")
print(f"MÉDIA: {RESULTADO:.2f}")
if RESULTADO >= 6:
    print(f"O ALUNO {ALUNO} FOI APROVADO!")

elif RESULTADO >= 5:
    print(f"O ALUNO {ALUNO} FICOU DE RECUPERAÇÃO!")

else:
    print(f"O ALUNO {ALUNO} FOI REPROVADO!")
