#como fariamos para verificar se cada email em tentativas esta em cadastrados?
#se ele for um email novo cadastre ele na varial cadastrados

cadastrados = {"ana@email.com", "joao@email.com", "maria@email.com"}
tentativas = ["joao@email.com","pedro@email.com", "ana@email.com", "lucas@email.com"]

print(cadastrados)
#o contador i ira se tornar cada item/valor dentro da lista tentaivas.
for email in tentativas:
    #como i vai ser um valor em tentaivas podemos usa-lo para checar se este valor esta em cadastro.
    if email in cadastrados:
        print(f"{email} ja cadastrado\n")
    else:
        cadastrados.add(email)
        print(f"{email} é novo, foi cadastrado\n")
        print(cadastrados)
