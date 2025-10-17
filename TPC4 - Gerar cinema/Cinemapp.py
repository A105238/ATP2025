import cinema as c
cinema1 = []
c.menu()
opcao = input(" Selecione a opção que deseja: ")
while opcao != "0":
    if opcao == "1":
        nome = input("Insira o nome do filme: ")
        total = int(input("Insira o total de lugares: "))
        sala = [total, [],nome]  # [nome, lista de lugares vendidos, total de lugares na sala]
        c.InserirSala(cinema1,sala)
    elif opcao == "2" :
        c.listarCinema(cinema1)
    elif opcao == "3" :
        filme = input("Insira o nome do filme: ")
        N = int(input("insira a quantidade de lugares que foram vendidos: "))
        while N > 0:
            lugar = int(input("insira o lugar:  "))
            c.vendeBilhete(cinema1,filme,lugar)
            N = N-1
    elif opcao == "4" :
        filme = input("Insira o nome do filme: ")
        lugar = int(input("insira o lugar: "))
        print(c.disponivel(cinema1,filme,lugar)) # perguntar ao stor por que que o booleano não aparece sem o print , e por que no resto não precisei fazer o mesmo
        
    elif opcao == "5" :
        c.listarDisponibilidade(cinema1)
        
    else:
        print("Opção inválida. Tente novamente. ")
    print()
    opcao = input("Selecione a próxima opção (se quiseres sair imprime o 0): ") # tem atualizar a opção se não fica sempre em loop
    c.menu()
    
print(f"Estas são as salas com os filmes em exibição atualmente1{cinema1}")
print("Ate a próxima!")