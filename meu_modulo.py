contato = []

def adicionar_contato(contatos, nome_contato, telefone_contato):
    contato = {
        "nome": nome_contato,
        "telefone": telefone_contato,
        "favorito": False
    }
    contatos.append(contato)
    print(f"\n=== Contato {nome_contato} adicionado com sucesso! ===")
  
    return 

def ver_contatos(contatos):
    print("\n=== Lista de Contatos ===")
    try:
        for indice, contato in enumerate(contatos, start=1):
            status = "★" if contato["favorito"] else " "
            nome_contato = contato["nome"]
            telefone_contato = contato["telefone"]
            print(f"{indice}. [{status}] {nome_contato} - Telefone: {telefone_contato}")
        return
    except IndexError:
        print("Nenhum contato encontrado.")
        return
    
def editar_contato_completo(contatos, indice_contato, novo_nome, novo_telefone):
    try:
        if indice_contato >= 0 and indice_contato < len(contatos):
            contatos[indice_contato]["nome"] = novo_nome
            contatos[indice_contato]["telefone"] = novo_telefone
            print(f"\n=== Contato {indice_contato + 1} atualizado com sucesso! ===")
        else:
            print("Índice de contato inválido.")    
    except IndexError:
        print("Nenhum contato encontrado.")
    return

def editar_nome_contato(contatos, indice_contato, novo_nome):
    try:
        if indice_contato >= 0 and indice_contato < len(contatos):
            contatos[indice_contato]["nome"] = novo_nome
            print(f"\n=== Nome do contato {indice_contato + 1} atualizado com sucesso! ===")
        else:
            print("Índice de contato inválido.")    
    except IndexError:
        print("Nenhum contato encontrado.")
    return

def editar_telefone_contato(contatos, indice_contato, novo_telefone):
    try:
        if indice_contato >= 0 and indice_contato < len(contatos):
            contatos[indice_contato]["telefone"] = novo_telefone
            print(f"\n=== Telefone do contato {indice_contato + 1} atualizado com sucesso! ===")
        else:
            print("Índice de contato inválido.")    
    except IndexError:
        print("Nenhum contato encontrado.")
    return


def favoritar_contato(contatos, indice_contato):
    try:
        if indice_contato >=0 and indice_contato < len(contatos):
            contatos[indice_contato]["favorito"] = True
            print(f"\n=== Contato {indice_contato + 1} favoritado com sucesso! ===")
        else:
            print("Índice de contato inválido.")    
    except IndexError:
        print("Nenhum contato encontrado.")
    return


def remover_contato(contatos, indice_contato):
    try:
        if indice_contato >= 0 and indice_contato < len(contatos):
            contato_removido = contatos.pop(indice_contato)
            print(f"\n=== Contato {contato_removido['nome']} removido com sucesso! ===")
        else:
            print("Índice de contato inválido.")    
    except IndexError:
        print("Nenhum contato encontrado.")
    return


def sanatizar_entrada_telefone(telefone_contato):
    if not telefone_contato.isdigit(): # Verifica se o telefone contém apenas dígitos
        print("\nTelefone inválido! Use apenas números.")
        if len(telefone_contato) < 8 or len(telefone_contato) > 15:
            print("Telefone inválido! Deve ter entre 8 e 15 dígitos.")
        return False
    return True


def sanatizar_entrada_nome(nome_contato):
    if any(char.isdigit() for char in nome_contato): # Verifica se o nome contém algum dígito
        print("\nNome inválido! Não use números.")
        return False # Indica que a validação falhou
    return True # Indica que a validação foi bem-sucedida