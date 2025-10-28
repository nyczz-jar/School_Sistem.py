import json

nome_usuario = input("Digite seu nome: ")

# Funções auxiliares para manipulação de arquivos
def salvar_arq(lista, nome_arquivo):
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        json.dump(lista, f, ensure_ascii=False)

def lendo_arq(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def obter_proximo_codigo(lista):
    if not lista:
        return 1
    else:
        return max(item['codigo'] for item in lista) + 1

def validar_codigo_existente(lista, codigo):
    return any(item['codigo'] == codigo for item in lista)

# Função genérica para incluir registros
def incluir_registro(lista, arquivo, campos):
    novo_item = {}
    novo_item['codigo'] = obter_proximo_codigo(lista)
    for campo in campos:
        novo_item[campo] = input(f"Digite {campo}: ")
    lista.append(novo_item)
    salvar_arq(lista, arquivo)
    print("Registro incluído com sucesso!")

# Função genérica para listar registros
def listar_registros(lista):
    if not lista:
        print("Nenhum registro encontrado.")
        return
    for item in lista:
        print(item)

# Função genérica para editar registros
def editar_registro(lista, arquivo, campos):
    try:
        codigo = int(input("Informe o código do registro a editar: "))
        for item in lista:
            if item['codigo'] == codigo:
                for campo in campos:
                    novo_valor = input(f"Novo valor para {campo} (atual: {item[campo]}): ")
                    if novo_valor.strip():
                        item[campo] = novo_valor
                salvar_arq(lista, arquivo)
                print("Registro atualizado com sucesso!")
                return
        print("Código não encontrado.")
    except ValueError:
        print("Código inválido.")

# Função genérica para excluir registros
def excluir_registro(lista, arquivo):
    try:
        codigo = int(input("Informe o código do registro a excluir: "))
        for item in lista:
            if item['codigo'] == codigo:
                confirmacao = input(f"Tem certeza que deseja excluir '{item}'? (sim/não): ").lower()
                if confirmacao == 'sim':
                    lista.remove(item)
                    salvar_arq(lista, arquivo)
                    print("Registro excluído com sucesso!")
                else:
                    print("Exclusão cancelada.")
                return
        print("Código não encontrado.")
    except ValueError:
        print("Código inválido.")

# Menus principais e secundários
def mostrar_menu_principal():
    print(f"\nBEM VINDO(A) AO MENU PRINCIPAL, {nome_usuario}")
    print("(1) Estudantes")
    print("(2) Professores")
    print("(3) Disciplinas")
    print("(4) Turmas")
    print("(5) Matrículas")
    print("(0) Sair")
    return input("Informe a opção desejada: ")

def mostrar_menu_operacoes(entidade_nome):
    print(f"\n***** [{entidade_nome.upper()}] MENU DE OPERAÇÕES *****")
    print("(1) Incluir")
    print("(2) Listar")
    print("(3) Editar")
    print("(4) Excluir")
    print("(0) Voltar ao Menu Principal")
    return input("Digite a opção desejada: ")

# Dicionário com informações dos módulos
modulos = {
  "1": {"nome": "Estudantes", "arquivo": "estudantes.json", "campos": ["nome", "cpf"]},
  "2": {"nome": "Professores", "arquivo": "professores.json", "campos": ["nome", "cpf"]},
  "3": {"nome": "Disciplinas", "arquivo": "disciplinas.json", "campos": ["nome"]},
  "4": {"nome": "Turmas", "arquivo": "turmas.json", "campos": ["codigo_professor", "codigo_disciplina"]},
  "5": {"nome": "Matrículas", "arquivo": "matriculas.json", "campos": ["codigo_turma", "codigo_estudante"]}
}

while True:

    opcao_um = mostrar_menu_principal()

    if opcao_um == '0':
        print("Você escolheu sair. Obrigado por utilizar nosso sistema!")
        break

    elif opcao_um in modulos.keys():

        modulo_atual = modulos[opcao_um]

        while True:

            entidade_lista = lendo_arq(modulo_atual["arquivo"])

            opcao_op = mostrar_menu_operacoes(modulo_atual["nome"])

            if opcao_op == '0':
                break

            elif opcao_op == '1':
                incluir_registro(entidade_lista, modulo_atual["arquivo"], modulo_atual["campos"])

            elif opcao_op == '2':
                listar_registros(entidade_lista)

            elif opcao_op == '3':
                editar_registro(entidade_lista, modulo_atual["arquivo"], modulo_atual["campos"])

            elif opcao_op == '4':
                excluir_registro(entidade_lista, modulo_atual["arquivo"])

            else:
                print("Opção inválida!")

    else:
      print("Opção inválida! Tente novamente.")