contador = 0
elegiveis = 0

while contador < 10:
    nome = input(f"Nome do candidato {contador + 1}: ")
    idade = int(input("Idade: "))

    if idade < 18:
        print(f"{nome} Candidato Inelegível")
    else:
        print(f"{nome} Candidato Elegivel")
        elegiveis += 1

    contador += 1

print("Total de candidatos elegíveis:", elegiveis)