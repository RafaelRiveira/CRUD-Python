clientes = []


def create(nome,servico,quantidade,valor):
    novo_cliente = {
        "Nome: ": nome,
        "Serviço: ": servico,
        "Quantidade: ": quantidade,
        "Valor (R$): ": valor,
        "Total (R$): ": quantidade * valor
    }

    clientes.append(novo_cliente)




