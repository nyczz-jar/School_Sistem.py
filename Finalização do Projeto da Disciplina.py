#Nome: Nycolas Adriano Pereira Soares.
#Curso: Raciocínio Computacional (11100010563_20251_05)
#Finalização da Primeira Versão do projeto da Disciplina.
#Tentativa com ajuda do professor Juliano Sartori Langaro. Obrigado Professor pelo suporte!
import json

Menu = []
entidade = []
estudantes = []
professores = []
disciplinas = []
turmas = []
matriculas = []
cod_estudant = []
nome_usuario = input("Digite seu nome: ")

def mostrar_menu_principal():
    print("\nBEM VINDO(A) AO MENU PRINCIPAL,", nome_usuario)
    print("\n(1) Estudantes.")
    print("(2) Professores.")
    print("(3) Disciplinas.")
    print("(4) Turmas.")
    print("(5) Matrículas.")
    print("(0) Sair.")

    return input("\nPor favor, informe a opção desejada: ")

def mostrar_menu_operacoes():
    print("\n(1) Incluir")
    print("(2) Listar")
    print("(3) Editar")
    print("(4) Excluir")
    print("(0) Voltar ao Menu Principal :)...")

    return input("\nDigite a opção desejada: ")

def incluir_estudante(lista_estudantes):
    #Função para incluir um(a) novo(a) estudante.

    #Recarrega lista antes de incluir (garante a atualização)
    estudantes = lendo_arq("estudantes.json")
    if not estudantes:
        estudantes = []
    print("\n***** [ESTUDANTES] MENU DE OPERAÇÕES *****")
    print("===== INCLUIR ESTUDANTE =====")
    cod_estudante = int(input("\nDigite um número para cadastrar o estudante: "))
    nome_est = input("Digite o nome do estudante: ")
    cpf_est = input("Digite o CPF: ")
    item = {"codigo": cod_estudante, "nome": nome_est, "cpf": cpf_est}
    lista_estudantes.append(item)
    salvar_arq(lista_estudantes, "estudantes.json")
    print(f"\nEstudante incluído com sucesso!")

def adicionando_professores(professor):
    #Função para incluir um(a) novo(a) professor.

    '''Lê se já tem professores cadastrados antes de incluir, para não
    sobrescrever por cima da lista existente'''
    professores = lendo_arq("professores.json")
    if not professores:
        professores = []
    print("\n***** [PROFESSORES] MENU DE OPERAÇÕES *****")
    print("===== INCLUIR PROFESSOR =====")
    codigo_professor = int(input("\nDigite um número para cadastrar o professor: "))
    nome_professor = input("Digite o nome do professor: ")
    cpf_professor = input("Digite o CPF: ")
    item = {"codigo": codigo_professor, "nome": nome_professor, "cpf": cpf_professor}
    professores.append(item)
    salvar_arq(professores, "professores.json")
    print(f"\nProfessor(a) incluído com sucesso!")

def adicionando_disciplinas(disciplina):
    # Função para incluir um(a) novo(a) professor.
    print("\n***** [DISCIPLINAS] MENU DE OPERAÇÕES *****")
    print("===== INCLUIR DISCIPLINA =====")
    disciplinas = lendo_arq("disciplinas.json")
    if not disciplinas:
        disciplinas = []
    cod_disci = int(input("\nDigite um número para cadastrar a disciplina: "))
    nome_disci = input("Digite o nome da disciplina: ")
    item = {"codigo": cod_disci, "nome": nome_disci}
    disciplinas.append(item)
    salvar_arq(disciplinas, "disciplinas.json")
    print(f"\ndisciplina incluída com sucesso!")

def adicionando_turma(turmas, professores, disciplinas):
    # Função para incluir uma nova turma.
    try:
        # Carrega as disciplinas e professores dos arquivos JSON
        try:
            print("\n***** [TURMAS] MENU DE OPERAÇÕES *****")
            print("===== INCLUIR TURMA =====")
            turmas = lendo_arq("turmas.json")  # Carrega as turmas salvas
            if not isinstance(turmas, list):  # Se o arquivo não é lista
                turmas = []
        except FileNotFoundError:
            turmas = []  # Se o arquivo não existir, ele vai inicializar como lista vazia

        disciplinas = lendo_arq("disciplinas.json")
        professores = lendo_arq("professores.json")

        # Verifica se os arquivos carregaram corretamente
        if not disciplinas or not isinstance(disciplinas, list):
            print(f"\nErro: Arquivo 'disciplinas.json' inválido ou vazio.")
            return
        if not professores or not isinstance(professores, list):
            print(f"\nErro: Arquivo 'professores.json' inválido ou vazio.")
            return

        # Solicita o código da turma.
        while True:
            cod_turma_input = input(f"\nDigite o código da turma: ")
            if cod_turma_input.isdigit():
                cod_turma = int(cod_turma_input)
                break
            else:
                print(f"\nEntrada inválida. Digite um número inteiro válido.")

        if any(turma.get("codigo") == cod_turma for turma in turmas):
            print(f"\nCódigo da turma já existe. Operação interrompida.")
            return

        # Solicita e valida o código do professor.
        while True:
            cod_professor_input = input(f"\nDigite o código do professor: ")
            if cod_professor_input.isdigit():
                cod_professor = int(cod_professor_input)
                break
            else:
                print(f"\nEntrada inválida. Digite um número inteiro válido.")

        if not any(professor.get("codigo") == cod_professor for professor in professores):
            print(f"\nCódigo do professor não encontrado. Operação interrompida.")
            return

        # Solicita e valida o código da disciplina
        while True:
            cod_disciplina_input = input(f"\nDigite o código da disciplina: ")
            if cod_disciplina_input.isdigit():
                cod_disciplina = int(cod_disciplina_input)
                break
            else:
                print(f"\nEntrada inválida. Digite um número inteiro válido.")

        if not any(disciplina.get("codigo") == cod_disciplina for disciplina in disciplinas):
            print(f"\nCódigo da disciplina não encontrado. Operação interrompida.")
            return

        # Adicionando a nova turma
        nova_turma = {
            "codigo": cod_turma,
            "professor": cod_professor,
            "disciplina": cod_disciplina,
        }
        turmas.append(nova_turma)
        salvar_arq(turmas, "turmas.json")
        print(f"\nTurma adicionada com sucesso!")

    except ValueError:
        print(f"\nErro inesperado de valor. Verifique as entradas.")

def adicionando_matricula(matriculas, turmas, estudantes):
    #Função para criar uma nova matrícula.
    try:
        print("\n***** [MATRÍCULAS] MENU DE OPERAÇÕES *****")
        print("===== INCLUIR MATRÍCULA =====")
        matriculas = lendo_arq("matriculas.json")
        estudantes = lendo_arq("estudantes.json")
        turmas = lendo_arq("turmas.json")
        codigo_turma = int(input(f"\nDigite o código da turma: "))
        codigo_estudante = int(input("Digite o código do estudante: "))

        # Validação: Verificar se a turma e o estudante existem
        if not any(t["codigo"] == codigo_turma for t in turmas):
            print(f"\nErro: Código de turma não encontrado.")
            return
        if not any(e["codigo"] == codigo_estudante for e in estudantes):
            print(f"\nErro: Código de estudante não encontrado.")
            return

        # Validação: Verificar se o estudante já está matriculado na mesma turma
        if any(m["codigo_turma"] == codigo_turma and m["codigo_estudante"] == codigo_estudante for m in matriculas):
            print(f"\nErro: Estudante já matriculado nessa turma.")
            return

        # Criar nova matrícula
        nova_matricula = {"codigo_turma": codigo_turma, "codigo_estudante": codigo_estudante}
        matriculas.append(nova_matricula)
        salvar_arq(matriculas, "matriculas.json")
        print(f"\nMatrícula realizada com sucesso!")

    except ValueError:
        print(f"\nErro: Digite apenas números inteiros para os códigos.")

def listar_estudantes(estudante):
    #Função para listar estudantes.
    print("\n***** [ESTUDANTES] MENU DE OPERAÇÕES *****")
    print("===== LISTANDO ESTUDANTES =====")

    #Carrega os arquivos necessários
    estudantes = lendo_arq("estudantes.json")
    if not estudantes:
        print(f"\nNão há registros de Estudantes.")
    else:
        print("\nLista de Estudantes:")
        for item in estudantes:
            print(f"{item['codigo']}. {item['nome']} - {item['cpf']}")

def listando_professores(professor):
    # Função para listar professores.
    print("\n***** [PROFESSORES] MENU DE OPERAÇÕES *****")
    print("===== LISTANDO PROFESSORES =====")

    #Carrega os arquivos necessários.
    professores = lendo_arq("professores.json")
    if not professores:
        print(f"\nNão há registros de professores.")
    else:
        print("\nLista de Professores:")
        for item in professores:
            print(f"{item['codigo']}. {item['nome']} - {item['cpf']}")

def listando_disciplinas(disciplina):
    # Função para listar disciplinas.

    print("\n***** [DISCIPLINAS] MENU DE OPERAÇÕES *****")
    print("===== LISTANDO DISCIPLINAS =====")

    #Carrega os arquivos necessários
    disciplinas = lendo_arq("disciplinas.json")
    if not disciplinas:
        print(f"\nNão há Disciplinas cadastradas.")
    else:
        print("\nLista de Disciplinas:")
        for item in disciplinas:
            print(f"{item['codigo']}. {item['nome']}")

def listando_turmas(turmas, professores, disciplinas):
    # Função para listar Turmas.

    print("\n***** [TURMAS] MENU DE OPERAÇÕES *****")
    print("===== LISTANDO TURMAS =====")
    #Busca se já há alguma turma cadastrada
    turmas = lendo_arq("turmas.json")
    disciplinas = lendo_arq("disciplinas.json")
    professores = lendo_arq("professores.json")
    if not turmas:
        print(f"\nNenhuma turma cadastrada.")
        return

    for turma in turmas:
        #Nome do professor
        # Buscar o professor pelo código
        professor = next((prof for prof in professores if prof["codigo"] == turma["professor"]), None)
        # Buscar a disciplina pelo código
        disciplina = next((disc for disc in disciplinas if disc["codigo"] == turma["disciplina"]), None)

        # Imprimir informações
        print(f"\nCódigo da Turma: {turma['codigo']}")
        print(f"Professor: {professor['nome'] if professor else 'Não encontrado.'}")
        print(f"Disciplina: {disciplina['nome'] if disciplina else 'Não encontrada.'}")
    print("-" * 30)

def listar_matriculas(matriculas, turmas, estudantes):
    # Função para listar matrículas.

    print("\n***** [MATRÍCULAS] MENU DE OPERAÇÕES *****")
    print("===== LISTANDO MATRÍCULAS =====")
    #Carrega dados necessários para ler e listar as matrículas corretamente.
    matriculas = lendo_arq("matriculas.json")
    estudantes = lendo_arq("estudantes.json")
    turmas = lendo_arq("turmas.json")
    #Função para listar todas as matrículas existentes.
    if not matriculas:
        print(f"\nNão há matrículas cadastradas.")
        return

    print("\n===== LISTA DE MATRÍCULAS =====")
    for m in matriculas:
        # Obter informações da turma e do estudante
        turma = next((t for t in turmas if t["codigo"] == m["codigo_turma"]), {})
        estudante = next((e for e in estudantes if e["codigo"] == m["codigo_estudante"]), {})
        turma_dados = f"Turma: {turma.get('codigo', 'N/A')}" if turma else "Turma não encontrada."
        estudante_dados = f"Estudante: Código: {estudante.get('codigo', 'N/A')}, Nome: {estudante.get('nome', 'N/A')}" if estudante else "Estudante não encontrado."
        print(f"{turma_dados} | {estudante_dados}")

def editar_registro_estudantes(estudante):
    # Função para editar registro de estudantes.

    #Função para editar um estudante existente.
    try:
        print("\n***** [ESTUDANTES] MENU DE OPERAÇÕES *****")
        print("===== EDITAR ESTUDANTE =====")
        #Carrega os arquivos necessários
        estudantes = lendo_arq("estudantes.json")
        codigo_edit = int(input(f"\nInforme o código do estudante a editar: "))
    except ValueError:
        print(f"\nCódigo inválido.")
        return
    estudante_encontrado = None
    for d in estudantes:
        if d['codigo'] == codigo_edit:
            estudante_encontrado = d
            break
    if estudante_encontrado is None:
        print(f"Estudante com código {codigo_edit} não encontrado.")
        return
    # Atualizar dados
    estudante_encontrado["codigo"] = int(input("\nDigite o novo CÓDIGO: "))
    estudante_encontrado['nome'] = input("Novo nome: ")
    estudante_encontrado['cpf'] = input("Novo CPF: ")
    salvar_arq(estudantes, "estudantes.json")
    print(f"\nAtualização feita com sucesso!")

def editar_registro_professores(professor):
    # Função para editar registro de professores

    #Função para editar um professor existente.
    try:
        print("\n***** [PROFESSORES] MENU DE OPERAÇÕES *****")
        print("===== EDITAR PROFESSOR =====")
        #Carrega os arquivos necessários
        professores = lendo_arq("professores.json")
        codigo_edit = int(input(f"\nInforme o código do Professor a editar: "))
    except ValueError:
        print(f"\nCódigo inválido.")
        return
    professor_encontrado = None
    for d in professores:
        if d['codigo'] == codigo_edit:
            professor_encontrado = d
            break
    if professor_encontrado is None:
        print(f"Professor com código {codigo_edit} não encontrado.")
        return
    # Atualizar dados
    professor_encontrado["codigo"] = int(input("\nDigite o novo CÓDIGO: "))
    professor_encontrado["nome"] = input("Digite o novo NOME: ")
    professor_encontrado["cpf"] = input("Digite o novo CPF: ")
    salvar_arq(professores, "professores.json")
    print(f"\nAtualização feita com sucesso!")

def editar_registro_disciplinas(disciplina):
    # Função para editar registro de disciplinas

    #Função para editar uma disciplina existente.
    try:
        print("\n***** [DISCIPLINAS] MENU DE OPERAÇÕES *****")
        print("===== EDITAR DISCIPLINA =====")
        #Carrega os arquivos necessários
        disciplinas = lendo_arq("disciplinas.json")
        codigo_edit = int(input(f"\nInforme o código da disciplina à editar: "))
    except ValueError:
        print(f"\nCódigo inválido.")
        return
    disciplina_encontrada = None
    for d in disciplinas:
        if d['codigo'] == codigo_edit:
            disciplina_encontrada = d
            break
    if disciplina_encontrada is None:
        print(f"\nDisciplina com código {codigo_edit} não encontrado.")
        return
    # Atualizando os novos dados
    disciplina_encontrada["codigo"] = int(input("\nDigite o novo CÓDIGO: "))
    disciplina_encontrada["nome"] = input("Novo nome: ")
    salvar_arq(disciplinas, "disciplinas.json")
    print(f"\nAtualização feita com sucesso!")

def editando_registro_turmas(turmas, professores, disciplinas):
    # Função para editar registro de turmas.

    # Função para editar uma turma existente.
    try:
        print("\n***** [TURMAS] MENU DE OPERAÇÕES *****")
        print("===== EDITAR TURMA =====")
        # Carrega os arquivos necessários
        turmas = lendo_arq("turmas.json")
        disciplinas = lendo_arq("disciplinas.json")
        professores = lendo_arq("professores.json")

        # Entrada do código da turma
        cod_turma = int(input(f"\nDigite o código da turma a ser editada: "))

        # Localizar turma pelo código
        indice_turma = next((i for i, t in enumerate(turmas) if t["codigo"] == cod_turma), None)

        # Caso turma não encontrada
        if indice_turma is None:
            print(f"\nErro: Turma não encontrada.")
            return

        turma = turmas[indice_turma]  # Obtém a turma pelo índice

        # Exibir informações atuais da turma
        print("\n===== INFORMAÇÕES DA TURMA =====")
        print(f"Código da Turma: {turma["codigo"]}")
        print(f"Código do Professor Atual: {turma["professor"]}")
        print(f"Código da Disciplina Atual: {turma["disciplina"]}")

        # Editar os dados da turma
        print("\n=== Edição da Turma ===")
        cod_professor = int(input("Digite o novo código do professor: "))
        if not any(professor["codigo"] == cod_professor for professor in professores):
            print(f"\nErro: Código do professor não encontrado.")
            return

        cod_disciplina = int(input("Digite o novo código da disciplina: "))
        if not any(disciplina["codigo"] == cod_disciplina for disciplina in disciplinas):
            print(f"\nErro: Código da disciplina não encontrado.")
            return

        # Confirmar alterações
        confirmacao = input(
            f"\nVocê deseja realmente salvar as alterações? (sim/não): ").strip().lower()
        if confirmacao != "sim":
            print(f"\nAlterações descartadas.")
            return

        # Atualizar dados da turma
        turma["professor"] = cod_professor
        turma["disciplina"] = cod_disciplina

        # Salvar alterações no arquivo JSON
        salvar_arq(turmas, "turmas.json")
        print(f"\nTurma editada e atualizada com sucesso!")

    except ValueError:
        print(f"\nErro: Entrada inválida. Utilize apenas números inteiros.")
    except Exception as e:
        print(f"\nErro inesperado: {e}")

def editando_registro_matriculas(matriculas, turmas, estudantes):
    # Função para editar registro de matrículas.

    #Função para editar uma matrícula existente.
    try:
        print("\n***** [MATRÍCULAS] MENU DE OPERAÇÕES *****")
        print("===== EDITAR MATRÍCULA =====")
        #Carrega os dados necessários.
        estudantes = lendo_arq("estudantes.json")
        turmas = lendo_arq("turmas.json")
        matriculas = lendo_arq("matriculas.json")
        # Solicitar a matrícula que será editada.
        codigo_turma = int(input(f"\nDigite o código da turma da matrícula a ser editada: "))
        codigo_estudante = int(input(f"Digite o código do estudante da matrícula a ser editada: "))

        # Localizar a matrícula.
        matricula = next(
            (m for m in matriculas if m["codigo_turma"] == codigo_turma and m["codigo_estudante"] == codigo_estudante),
            None)
        if not matricula:
            print(f"\nErro: Matrícula não encontrada.")
            return

        # Exibir os dados atuais da matrícula.
        print("\n===== MATRÍCULA ENCONTRADA =====")
        print(f"Código da Turma: {matricula['codigo_turma']}")
        print(f"Código do Estudante: {matricula['codigo_estudante']}")

        # Solicitar novos dados.
        novo_codigo_turma = int(input(f"\nDigite o novo código da turma: "))
        novo_codigo_estudante = int(input("Digite o novo código do estudante: "))

        # Validação: Verificar se a nova turma e o novo estudante existem.
        if not any(t["codigo"] == novo_codigo_turma for t in turmas):
            print(f"\nErro: Novo código de turma não encontrado.")
            return
        if not any(e["codigo"] == novo_codigo_estudante for e in estudantes):
            print(f"\nErro: Novo código de estudante não encontrado.")
            return

        # Evitar duplicação de matrícula.
        if any(m["codigo_turma"] == novo_codigo_turma and m["codigo_estudante"] == novo_codigo_estudante for m in
               matriculas):
            print(f"\nErro: Matrícula já existente com os novos códigos.")
            return

        # Atualizar a matrícula.
        matricula["codigo_turma"] = novo_codigo_turma
        matricula["codigo_estudante"] = novo_codigo_estudante
        salvar_arq(matriculas, "matriculas.json")
        print("Matrícula atualizada com sucesso!")

    except ValueError:
        print("Erro: Digite apenas números inteiros para os códigos.")

def excluir_registro_estudantes(estudante):
    #Função para excluir registro de estudantes.

    #Função para excluir:
    try:
        print("\n***** [ESTUDANTES] MENU DE OPERAÇÕES *****")
        print("===== EXCLUIR ESTUDANTE =====")
        #Carrega os dados necessários para excluir.
        estudantes = lendo_arq("estudantes.json")
        cod_remover = int(input(f"\nDigite o código do estudante para remover: "))
    except ValueError:
        print(f"\nCódigo inválido.")
        return
    for d in estudantes:
        if d['codigo'] == cod_remover:
            confirmacao = input(f"Tem certeza que deseja excluir '{d['nome']}'? (sim/não): ").strip().lower()
            if confirmacao == 'sim':
                estudantes.remove(d)
                salvar_arq(estudantes, "estudantes.json")
                print(f"\nEstudante removido com sucesso!")
            else:
                print(f"\nRemoção cancelada.")
            break
    else:
        print(f"\nCódigo {cod_remover} não encontrado.")

def excluir_registro_professores(professor):
    # Função para excluir registro de professores.

    #Função para funcionamento do menu.
    try:
        print("\n***** [PROFESSORES] MENU DE OPERAÇÕES *****")
        print("===== EXCLUIR PROFESSOR =====")
        #Carrega os dados necessários
        professores = lendo_arq("professores.json")
        cod_remover = int(input(f"\nDigite o código do professor para remover: "))
    except ValueError:
        print(f"\nCódigo inválido.")
        return
    for d in professores:
        if d['codigo'] == cod_remover:
            confirmacao = input(f"Tem certeza que deseja excluir '{d['nome']}'? (sim/não): ").strip().lower()
            if confirmacao == 'sim':
                professores.remove(d)
                salvar_arq(professores, "professores.json")
                print(f"\nProfessor(a) removido com sucesso!")
            else:
                print(f"\nRemoção cancelada.")
            break
    else:
        print(f"\nCódigo {cod_remover} não encontrado.")

def excluir_registro_disciplinas(disciplina):
    # Função para excluir registro de disciplinas.

    #Função para funcionamento do menu.
    try:
        print("\n***** [DISCIPLINAS] MENU DE OPERAÇÕES *****")
        print("===== EXCLUIR DISCIPLINA =====")
        #Carrega os dados necessários.
        disciplinas = lendo_arq("disciplinas.json")
        cod_remover = int(input(f"\nDigite o código da disciplina para remover: "))
    except ValueError:
        print(f"\nCódigo inválido.")
        return
    for d in disciplinas:
        if d['codigo'] == cod_remover:
            confirmacao = input(f"Tem certeza que deseja excluir '{d['nome']}'? (sim/não): ").strip().lower()
            if confirmacao == 'sim':
                disciplinas.remove(d)
                salvar_arq(disciplinas, "disciplinas.json")
                print(f"\nDisciplina removida com sucesso!")
            else:
                print(f"\nRemoção cancelada.")
            break
    else:
        print(f"\nCódigo {cod_remover} não encontrado.")

def excluindo_registro_turmas(turmas, professores, disciplinas):
    # Função para excluir registro de turmas.

    #Função para funcionamento deo menu.
    try:
        print("\n***** [TURMAS] MENU DE OPERAÇÕES *****")
        print("===== EXCLUIR TURMA =====")
        #Carrega os dados necessários
        turmas = lendo_arq("turmas.json")
        disciplinas = lendo_arq("disciplinas.json")
        professores = lendo_arq("professores.json")
        cod_turma = int(input(f"\nDigite o código da turma que deseja excluir: "))
        turma = next((t for t in turmas if t["codigo"] == cod_turma), None)

        #Caso não haja nenhuma turma existente:
        if not turma:
            print(f"\nNenhuma turma encontrada.")
            return

        #Confirmação antes de excluir:
        confirmar = input(f"Tem certeza que deseja excluir a turma "f"{cod_turma}? (sim/não): ").strip().lower()
        if confirmar == 'sim':
            turmas.remove(turma)
            salvar_arq(turmas, "turmas.json")
            print(f"\nTurma excluida com sucesso!" )
        else:
            print(f"\nExclusão cancelada.")
    except ValueError:
        print(f"\nEntrada Inválida. Utilize somente números inteiros (1,2,3...)")

def excluir_registro_matriculas(matriculas):
    #Função para excluir uma matrícula.
    try:
        print("\n***** [MATRÍCULAS] MENU DE OPERAÇÕES *****")
        print("===== EXCLUIR MATRÍCULA =====")
        #Carrega os dados necessários
        estudantes = lendo_arq("estudantes.json")
        turmas = lendo_arq("turmas.json")
        matriculas = lendo_arq("matriculas.json")
        codigo_turma = int(input("Digite o código da turma da matrícula a ser excluída: "))
        codigo_estudante = int(input("Digite o código do estudante da matrícula a ser excluída: "))

        # Verificar se a matrícula existe
        matricula = next((m for m in matriculas if m["codigo_turma"] == codigo_turma and m["codigo_estudante"] == codigo_estudante),None)
        if not matricula:
            print(f"\nMatrícula não encontrada.")
            return

        # Remover a matrícula
        matriculas.remove(matricula)
        salvar_arq(matriculas, "matriculas.json")
        print("Matrícula excluída com sucesso!")

    except ValueError:
        print(f"\nErro: Digite apenas números inteiros para os códigos.")

def salvar_arq(lista, nome_arquivo):
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        json.dump(lista, f, ensure_ascii=False)

def lendo_arq(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

while True:
    #inicializar listas
    #lista estudantes: ler arquivo estudantes.json e adicionar caso exista, os estudantes na lista

    opcao_um = mostrar_menu_principal()

    if opcao_um == "0":
        print("Você escolheu sair. Obrigado, volte sempre!")
        break

    elif opcao_um not in ["1", "2", "3", "4", "5"]:
        print("Opção inválida!")
        continue  # Volta ao início do loop

    # Define a entidade e o título do menu com base na opção
    elif opcao_um == "1":
        #Menu Estudantes
        while True:
            print("\n***** [ESTUDANTES] MENU DE OPERAÇÕES *****")
            opcao_op = mostrar_menu_operacoes()

            if opcao_op == "0":
                print(f"\nVocê escolheu voltar. ")
                break

            elif opcao_op == "1":
                incluir_estudante(estudantes)

            elif opcao_op == "2":
                listar_estudantes(estudantes)

            elif opcao_op == "3":
                editar_registro_estudantes(estudantes)

            elif opcao_op == "4":
                excluir_registro_estudantes(estudantes)

            else:
                print(f"\nOpção inválida. Tente novamente por favor! ")

    elif opcao_um == "2":
        #Menu Professores

        while True:
            professores = lendo_arq("professores.json")
            print("\n***** [PROFESSORES] MENU DE OPERAÇÕES *****")
            opcao_op = mostrar_menu_operacoes()

            if opcao_op == "0":
                print(f"\nVocê escolheu voltar. ")
                break

            elif opcao_op == "1":
                #Adicionando Professores:
                adicionando_professores(professores)
            #opção de listar professores:
            elif opcao_op == "2":
                listando_professores(professores)

            elif opcao_op == "3":
                #Editando Professores.
                editar_registro_professores(professores)

            elif opcao_op == "4":
                excluir_registro_professores(professores)

            else:
                print(f"\nOpção inválida. Tente novamente por favor. ")

    elif opcao_um == "3":
        #Menu Disciplinas.

        while True:
            print("\n***** [DISCIPLINAS] MENU DE OPERAÇÕES *****")
            opcao_op = mostrar_menu_operacoes()

            if opcao_op == "0":
                print(f"\nVocê escolheu voltar.")
                break

            elif opcao_op == "1":
                adicionando_disciplinas(disciplinas)

            elif opcao_op == "2":
                listando_disciplinas(disciplinas)

            elif opcao_op == "3":
                editar_registro_disciplinas(disciplinas)

            elif opcao_op == "4":
                excluir_registro_disciplinas(disciplinas)

            else:
                print(f"\nOpção inválida, tente novamente por favor. ")

    elif opcao_um == "4":
        #Menu turmas:

        while True:

            print("\n***** [TURMAS] MENU DE OPERAÇÕES *****")
            opcao_op = mostrar_menu_operacoes()

            if opcao_op == "0":
                print(f"\nVocê escolheu voltar.")
                break

            elif opcao_op == "1":
                adicionando_turma(turmas, professores, disciplinas)

            elif opcao_op == "2":
                listando_turmas(turmas, professores, disciplinas)

            elif opcao_op == "3":
                editando_registro_turmas(turmas, professores, disciplinas)

            elif opcao_op == "4":
                excluindo_registro_turmas(turmas, professores, disciplinas)

            else:
                print(f"\nOpção inválida, tente novamente por favor. ")
    elif opcao_um == "5":
        #Menu Matriculas

        while True:

            print("\n***** [MATRÍCULAS] MENU DE OPERAÇÕES *****")
            opcao_op = mostrar_menu_operacoes()

            if opcao_op == "0":
                print(f"\nVocê escolheu voltar.")
                break

            elif opcao_op == "1":
                adicionando_matricula(matriculas, turmas, estudantes)

            elif opcao_op == "2":
                listar_matriculas(matriculas, turmas, estudantes)

            elif opcao_op == "3":
                editando_registro_matriculas(matriculas, turmas, estudantes)

            elif opcao_op == "4":
                excluir_registro_matriculas(matriculas)

            else:
                print(f"\nOpção inválida, tente novamente por favor. ")