#crie um dicionario chamado produto com as chaves abaixo e depois
#mostre cada informação acessando pela chave:
# "nome": "notebook"
#"preco": 3500.00
#"estoque" 12
#então troque:
#"nome" = "desktop"
#"e preco" = 100000.00
# e adicone a chave:
#"disponivel = true"

produto = {
    "nome": "notebook",
    "preco": 3500.00,
    "estoque": 12
}

print(produto["nome"])
print(produto["preco"])
print(produto["estoque"])

produto["nome"] = "desktop"
produto["preco"] = 100000.00
produto["disponivel"] = True

print(produto)