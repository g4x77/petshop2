import os
import matplotlib.pyplot as plt

usuarios = []
produtos = []
servicos = []
compras = []
agendamentos = []


def salvar_relatorio():
    with open('usuarios.txt', 'w') as f:
        for u in usuarios:
            f.write(f"{u['login']},{u['senha']},{u['perfil']}\n")

    with open('produtos.txt', 'w') as f:
        for p in produtos:
            f.write(f"{p['id']},{p['desc']},{p['tipo']},{p['valor']}\n")

    with open('servicos.txt', 'w') as f:
        for s in servicos:
            f.write(f"{s['id']},{s['desc']},{s['tipo']},{s['horarios']},{s['valor']}\n")

    print("Relatórios salvos com sucesso!")


def carregar_backup():
    global usuarios, produtos, servicos
    if os.path.exists('usuarios.txt'):
        with open('usuarios.txt', 'r') as f:
            usuarios = []
            for line in f:
                login, senha, perfil = line.strip().split(',')
                usuarios.append({'login': login, 'senha': senha, 'perfil': perfil})

    if os.path.exists('produtos.txt'):
        with open('produtos.txt', 'r') as f:
            produtos = []
            for line in f:
                id_, desc, tipo, valor = line.strip().split(',')
                produtos.append({'id': int(id_), 'desc': desc, 'tipo': tipo, 'valor': float(valor)})

    if os.path.exists('servicos.txt'):
        with open('servicos.txt', 'r') as f:
            servicos = []
            for line in f:
                id_, desc, tipo, horarios, valor = line.strip().split(',')
                servicos.append(
                    {'id': int(id_), 'desc': desc, 'tipo': tipo, 'horarios': horarios, 'valor': float(valor)})

    print("Backup carregado com sucesso!")

def cadastrar_usuario():
    login = input("Novo login: ")
    existe = any(u['login'] == login for u in usuarios)
    if existe:
        print("Login já existe.")
        return
    senha = input("Senha: ")
    perfil = input("Perfil (ADM/CLIENTE): ").upper()
    if perfil in ['ADM', 'CLIENTE']:
        usuarios.append({'login': login, 'senha': senha, 'perfil': perfil})
        print("Usuário cadastrado!")
    else:
        print("Perfil inválido.")


def login_adm():
    login = input("Digite seu login: ")
    senha = input("Digite sua senha: ")
    for u in usuarios:
        if u['login'] == login and u['senha'] == senha and u['perfil'] == 'ADM':
            return u
    return None


def cadastrar_item():
    tipo = input("Tipo (produto/servico): ").lower()
    desc = input("Descrição: ")
    valor = float(input("Valor: "))
    if tipo == 'servico':
        horarios = input("Horários disponíveis: ")
        servicos.append(
            {'id': len(servicos) + len(produtos) + 1, 'desc': desc, 'tipo': tipo, 'horarios': horarios, 'valor': valor})
    elif tipo == 'produto':
        produtos.append({'id': len(produtos) + len(servicos) + 1, 'desc': desc, 'tipo': tipo, 'valor': valor})
    else:
        print("Tipo inválido.")
        return
    print("Cadastrado com sucesso!")


def buscar_item():
    busca = input("Buscar por descrição: ").lower()
    encontrados = [p for p in produtos + servicos if busca in p['desc'].lower()]
    if encontrados:
        for item in encontrados:
            print(f"ID: {item['id']}, Desc: {item['desc']}, Tipo: {item['tipo']}, Valor: {item['valor']}")
    else:
        print("Nenhum encontrado.")


def atualizar_item():
    id_item = int(input("ID do item a atualizar: "))
    for item in produtos + servicos:
        if item['id'] == id_item:
            item['desc'] = input("Nova descrição: ")
            item['valor'] = float(input("Novo valor: "))
            if 'horarios' in item:
                item['horarios'] = input("Novos horários: ")
            print("Atualizado!")
            return
    print("ID não encontrado.")


def remover_item():
    id_item = int(input("ID do item a remover: "))
    for lista in [produtos, servicos]:
        for item in lista:
            if item['id'] == id_item:
                lista.remove(item)
                print("Removido!")
                return
    print("ID não encontrado.")


def listar_por_tipo():
    tipo = input("Tipo para listar (produto/servico): ").lower()
    lista = produtos if tipo == 'produto' else servicos
    for item in lista:
        print(f"ID: {item['id']}, Desc: {item['desc']}, Valor: {item['valor']}")


def relatorio_vendas():
    total_vendas = sum(c['total'] for c in compras)
    print(f"Total de vendas: R$ {total_vendas:.2f}")


def ordenar_produtos_por_preco():
    produtos_ordenados = sorted(produtos, key=lambda x: x['valor'])
    print("Produtos ordenados por preço:")
    for p in produtos_ordenados:
        print(f"ID: {p['id']}, Desc: {p['desc']}, Valor: {p['valor']}")


def estatisticas_gerais():
    total_produtos = len(produtos)
    total_servicos = len(servicos)
    total_usuarios = len(usuarios)
    print(f"Total de produtos: {total_produtos}")
    print(f"Total de serviços: {total_servicos}")
    print(f"Total de usuários: {total_usuarios}")


def gerar_grafico_vendas():
    if not compras:
        print("Nenhuma venda para gerar gráfico.")
        return
    produtos_vendidos = {}
    for c in compras:
        pid = c['produto_id']
        if pid in produtos_vendidos:
            produtos_vendidos[pid] += c['quantidade']
        else:
            produtos_vendidos[pid] = c['quantidade']

    nomes = [next((p['desc'] for p in produtos if p['id'] == pid), f"Produto {pid}") for pid in produtos_vendidos]
    quantidades = list(produtos_vendidos.values())

    plt.bar(nomes, quantidades)
    plt.xlabel('Produtos')
    plt.ylabel('Quantidade Vendida')
    plt.title('Gráfico de Vendas de Produtos')
    plt.show()

def login_cliente():
    login = input("Digite seu login: ")
    senha = input("Digite sua senha: ")
    for u in usuarios:
        if u['login'] == login and u['senha'] == senha and u['perfil'] == 'CLIENTE':
            return u
    return None


def comprar_produto(user):
    print("Produtos disponíveis:")
    for p in produtos:
        print(f"ID: {p['id']}, Desc: {p['desc']}, Valor: {p['valor']}")
    id_prod = int(input("ID do produto: "))
    qtd = int(input("Quantidade: "))
    for p in produtos:
        if p['id'] == id_prod:
            total = p['valor'] * qtd
            compras.append({'cliente_login': user['login'], 'produto_id': id_prod, 'quantidade': qtd, 'total': total})
            print(f"Compra realizada! Total: R$ {total:.2f}")
            return
    print("Produto não encontrado.")


def agendar_servico(user):
    print("Serviços disponíveis:")
    for s in servicos:
        print(f"ID: {s['id']}, Desc: {s['desc']}, Horários: {s['horarios']}, Valor: {s['valor']}")
    id_serv = int(input("ID do serviço: "))
    data = input("Data (DD/MM/AAAA): ")
    hora = input("Hora: ")
    for s in servicos:
        if s['id'] == id_serv:
            agendamentos.append({'cliente_login': user['login'], 'servico_id': id_serv, 'data': data, 'hora': hora})
            print("Agendamento realizado!")
            return
    print("Serviço não encontrado.")


def historico_compras(user):
    historico = [c for c in compras if c['cliente_login'] == user['login']]
    if historico:
        for c in historico:
            print(f"Produto ID: {c['produto_id']}, Qtd: {c['quantidade']}, Total: {c['total']}")
    else:
        print("Nenhuma compra encontrada.")


def cancelar_agendamento(user):
    print("Seus agendamentos:")
    ags = [a for a in agendamentos if a['cliente_login'] == user['login']]
    for a in ags:
        print(f"ID Serviço: {a['servico_id']}, Data: {a['data']}, Hora: {a['hora']}")
    id_serv = int(input("ID do serviço a cancelar: "))
    for a in agendamentos:
        if a['cliente_login'] == user['login'] and a['servico_id'] == id_serv:
            agendamentos.remove(a)
            print("Cancelado!")
            return
    print("Agendamento não encontrado.")


def ver_agendamentos_ativos(user):
    ags = [a for a in agendamentos if a['cliente_login'] == user['login']]
    if ags:
        for a in ags:
            print(f"ID Serviço: {a['servico_id']}, Data: {a['data']}, Hora: {a['hora']}")
    else:
        print("Nenhum agendamento ativo.")


def calcular_total_gasto(user):
    total = sum(c['total'] for c in compras if c['cliente_login'] == user['login'])
    print(f"Total gasto: R$ {total:.2f}")

while True:
    print("\n=== MENU PRINCIPAL - PETSERTÃO PETSHOP ===")
    print("1 - Gerenciar produtos e serviços (ADM)")
    print("2 - Comprar produtos e agendar serviços (CLIENTE)")
    print("3 - Cadastrar usuário")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        user = login_adm()
        if not user:
            print("Acesso negado. Apenas ADM pode gerenciar ou login incorreto.")
        else:
            while True:
                print("\n=== MENU ADM - GERENCIAR PRODUTOS E SERVIÇOS ===")
                print("1 - Cadastrar produto/serviço")
                print("2 - Buscar produto/serviço")
                print("3 - Atualizar produto/serviço")
                print("4 - Remover produto/serviço")
                print("5 - Listar por tipo")
                print("6 - Relatório de vendas")
                print("7 - Ordenar produtos por preço")#livre
                print("8 - Estatísticas gerais")#livre
                print("9 - Gerar gráfico de vendas")
                print("10 - Backup (Salvar/Carregar)")
                print("0 - Voltar")
                sub_opcao = input("Escolha uma opção: ")

                if sub_opcao == '1':
                    cadastrar_item()
                elif sub_opcao == '2':
                    buscar_item()
                elif sub_opcao == '3':
                    atualizar_item()
                elif sub_opcao == '4':
                    remover_item()
                elif sub_opcao == '5':
                    listar_por_tipo()
                elif sub_opcao == '6':
                    relatorio_vendas()
                elif sub_opcao == '7':
                    ordenar_produtos_por_preco()
                elif sub_opcao == '8':
                    estatisticas_gerais()
                elif sub_opcao == '9':
                    gerar_grafico_vendas()
                elif sub_opcao == '10':
                    salvar_relatorio()
                    carregar_backup()
                elif sub_opcao == '0':
                    break
                else:
                    print("Opção inválida.")

    elif opcao == '2':
        user = login_cliente()
        if not user:
            print("Acesso negado. Apenas CLIENTE pode comprar/agendar ou login incorreto.")
        else:
            while True:
                print("\n=== MENU CLIENTE - COMPRAR E AGENDAR ===")
                print("1 - Comprar produto")
                print("2 - Agendar serviço")
                print("3 - Histórico de compras")
                print("4 - Cancelar agendamento")
                print("5 - Ver agendamentos ativos")#livre
                print("6 - Calcular total gasto")#livre
                print("0 - Voltar")
                sub_opcao = input("Escolha uma opção: ")

                if sub_opcao == '1':
                    comprar_produto(user)
                elif sub_opcao == '2':
                    agendar_servico(user)
                elif sub_opcao == '3':
                    historico_compras(user)
                elif sub_opcao == '4':
                    cancelar_agendamento(user)
                elif sub_opcao == '5':
                    ver_agendamentos_ativos(user)
                elif sub_opcao == '6':
                    calcular_total_gasto(user)
                elif sub_opcao == '0':
                    break
                else:
                    print("Opção inválida.")

    elif opcao == '3':
        cadastrar_usuario()

    elif opcao == '0':
        salvar_relatorio()
        print("Saindo...")
        break
    else:
        print("Opção inválida.")