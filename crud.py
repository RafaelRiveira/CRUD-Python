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
            print(f"ID:{i}\nCliente: {cliente["Nome"]}\nServiço: {cliente["Serviço"]}\nQuantidade: {cliente["Quantidade"]}\nTotal: {cliente["Total"]}")

def update(nome_busca, nova_quantidade):
    for item in clientes:
        if item['Nome'] == nome_busca:
            item['Quantidade'] = nova_quantidade
            item['Total'] = nova_quantidade * item["Valor"]
            print(f"A quantidade de {nome_busca} foi atualizada para {nova_quantidade}.")
            return 
            
    print("Não foi possível encontrar o cliente.")

def delete(cliente_alvo):
    global clientes

    clientes = [cliente for cliente in clientes if cliente["Nome"]!= cliente_alvo]
    print(f"Cliente: {cliente_alvo} foi removido com sucesso")
create("Rafael", "Internet 500Gb", 2, 149.99)
create("João", "Internet 100Gb", 2, 69.99)

read()

update('Rafael',1)

read()

delete("Rafael")

read()