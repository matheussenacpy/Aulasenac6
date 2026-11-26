for aluno in range(1, 11):
    nota = float(input(f"Digite a nota do aluno {aluno}: "))
# Quanto menor for a nota do aluno digitada, pior vai ser a categoria.
    if nota < 0 or nota > 10:
        print(f"Aluno {aluno}: Nota inválida")
    elif nota == 10:
        print(f"Aluno {aluno}: Categoria 1 - Nota 10 (Perfeito)")
    elif nota >= 9:
        print(f"Aluno {aluno}: Categoria 2 - Excelente")
    elif nota >= 8:
        print(f"Aluno {aluno}: Categoria 3 - Muito bom")
    elif nota >= 7:
        print(f"Aluno {aluno}: Categoria 4 - Bom")
    elif nota >= 6:
        print(f"Aluno {aluno}: Categoria 5 - Satisfatório")
    elif nota >= 5:
        print(f"Aluno {aluno}: Categoria 6 - Regular")
    elif nota >= 4:
        print(f"Aluno {aluno}: Categoria 7 - Insuficiente")
    elif nota >= 3:
        print(f"Aluno {aluno}: Categoria 8 - Fraco")
    elif nota >= 2:
        print(f"Aluno {aluno}: Categoria 9 - Muito fraco")
    else:
        print(f"Aluno {aluno}: Categoria 10 - Crítico")