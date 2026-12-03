#como fariamos para remover as duplicatas sem alterar a lista via um comando?
cidades =  ["rio de janeiro", "niteroi", "são paulo", "rio de janeiro", "niteroi",
            "belo horizonte", "são paulo", "rio de janeiro"]

#converterá a lista para (set) o que removera as duplicatas
sem_duplicatas = set(cidades)
#Neste caso fara a primeira conversão para o (SET) e removera as duplicatas e depois de volta para lista
sem_duplicatas = (set(cidades))
print(sem_duplicatas)
