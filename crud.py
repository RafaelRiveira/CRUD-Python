clientes = []


def create(nome,servico,quantidade,valor):
    novo_cliente = {
        "Nome": nome,
        "Serviço": servico,
        "Quantidade": quantidade,
        "Valor": valor,
        "Total": quantidade * valor
    }

    clientes.append(novo_cliente)
  


def read():
    if not clientes:
        "Não há clientes cadastrados"
    else:
        for i,cliente in enumerate(clientes):
            print(f"ID:{i}\nCliente: {cliente["Nome"]}\nServiço: {cliente["Serviço"]}")




create("Rafael", "Internet 500Gb", 2, 149.99)

read()