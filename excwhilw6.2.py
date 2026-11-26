soma = 0

while True:
    valor = float(input("Digite um valor (0 para finalizar): "))

    if valor == 0:
        break

    soma += valor

print("Soma total:", soma)