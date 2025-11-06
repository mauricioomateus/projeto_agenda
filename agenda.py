
import meu_modulo 

lista_contatos = meu_modulo.contato

while True:
    print("\n === Menu da agenda de contatos ===" \
          "\n1 - Adicionar contato" \
          "\n2 - Ver contatos" \
          "\n3 - Editar contato"
          "\n4 - Favoritar contato"
          "\n5 - Remover contato"
          "\n6 - Sair")

    escolha = int(input("\nEscolha uma opção: "))

    if escolha == 1:
        nome_contato = input("\nDigite o nome do contato a ser adicionado: ")
        telefone_contato = input("Digite o telefone do contato a ser adicionado (Apenas numeros): ")
        
        sanatizar_nome = meu_modulo.sanatizar_entrada_nome(nome_contato)
        sanatizar_telefone = meu_modulo.sanatizar_entrada_telefone(telefone_contato)

        if sanatizar_nome and sanatizar_telefone:
            meu_modulo.adicionar_contato(lista_contatos, nome_contato, telefone_contato)

    elif escolha == 2:
        meu_modulo.ver_contatos(lista_contatos)
    elif escolha == 3:
        meu_modulo.ver_contatos(lista_contatos)
        indice_editar = int(input("\nDigite qual contato será editado: ")) - 1
        escolha_contato = int(input("\n1 - Editar nome do contato" \
                                    "\n2 - Editar telefone do contato" \
                                    "\n3 - Para editar o nome e telefone do contato" \
                                    "\nEscolha uma opção: "))
        if escolha_contato == 1:
            novo_nome = input("Digite o novo nome do contato: ")
            sanatizar_nome = meu_modulo.sanatizar_entrada_nome(novo_nome)
            if sanatizar_nome:
                meu_modulo.editar_nome_contato(lista_contatos, indice_editar, novo_nome)
        elif escolha_contato == 2:
            novo_telefone = input("Digite o novo telefone do contato: ")
            if meu_modulo.sanatizar_entrada_telefone(novo_telefone):
                meu_modulo.editar_telefone_contato(lista_contatos, indice_editar, novo_telefone)
            
        elif escolha_contato == 3:
            novo_nome = input("Digite o novo nome do contato: ")
            novo_telefone = input("Digite o novo telefone do contato: ")

            sanatizar_nome = meu_modulo.sanatizar_entrada_nome(novo_nome)
            sanatizar_telefone = meu_modulo.sanatizar_entrada_telefone(novo_telefone)
            
            if sanatizar_nome and sanatizar_telefone:
                meu_modulo.editar_contato_completo(lista_contatos, indice_editar, novo_nome, novo_telefone)
        else:
            print("Opção inválida.")
    elif escolha == 4:
        indice_favorito = int(input("\nDigite qual contato será favoritado: ")) - 1
        meu_modulo.favoritar_contato(lista_contatos, indice_favorito)
        meu_modulo.ver_contatos(lista_contatos)
    elif escolha == 5:
        indice_remover = int(input("\nDigite qual contato será removido: ")) - 1
        meu_modulo.remover_contato(lista_contatos, indice_remover)
    if escolha == 6:
        print("Saindo da agenda de contatos...")
        break
