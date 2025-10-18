# Cadastro de Produtos
# Peça o nome e preço de 5 produtos usando um laço for.
# Ao final, exiba o nome de todos e a soma total dos preços.
nomes = []      
total = 0.0     
for i in range(5):
    nome_produto = input(f"Digite o nome do {i+1}º produto: ")
    preco_produto = float(input(f"Digite o preço do {i+1}º produto: "))
    nomes.append(nome_produto)   
    total += preco_produto       
print("\n--- RESUMO ---")
print("Produtos cadastrados:")
for nome in nomes:
    print("-", nome)
print(f"Total a pagar: R$ {total:.2f}")