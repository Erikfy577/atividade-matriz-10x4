matriz = [
    ["Joao", "20", "111.111.111-11", "Estudante"],
    ["Maria", "22", "222.222.222-22", "Caixa"],
    ["Pedro", "19", "333.333.333-33", "Estagiario"],
    ["Ana", "21", "444.444.444-44", "Vendedora"],
    ["Lucas", "23", "555.555.555-55", "Estudante"],
    ["Julia", "20", "666.666.666-66", "Recepcionista"],
    ["Marcos", "25", "777.777.777-77", "Motorista"],
    ["Fernanda", "18", "888.888.888-88", "Estudante"],
    ["Rafael", "24", "999.999.999-99", "Suporte de TI"],
    ["Beatriz", "22", "000.000.000-00", "Atendente"]
]

while True:
    resp = input("\nDeseja alterar algum dado de alguem? (s/n): ")
    if resp.lower() != 's':
        break

    print("\nPessoas:")
    for i in range(10):
        print(f"{i} - {matriz[i][0]}")

    linha = int(input("\nQual o numero da pessoa? (0 a 9): "))
    
    campo = input("Qual dado deseja alterar? (nome, idade, cpf, profissao): ").lower()

    coluna = -1
    if campo == "nome":
        coluna = 0
    elif campo == "idade":
        coluna = 1
    elif campo == "cpf":
        coluna = 2
    elif campo == "profissao" or campo == "profissão":
        coluna = 3
    else:
        print("Campo invalido!")
        continue

    while True:
        novo_dado = input(f"Digite o novo valor para {campo}: ")
        matriz[linha][coluna] = novo_dado

        print(f"Linha atual: {matriz[linha]}")
        certo = input("Os dados estao corretos? (s/n): ")

        if certo.lower() == 's':
            break

    print("\nLista de nomes:")
    for i in range(10):
        print(matriz[i][0])