def menu():
    print("""============Menu==========""")
    print("1) Inserir Sala ")
    print("2) listar Cinema")
    print("3) Lugares vendidos")
    print("4) Disponibilidade de lugares")
    print("5) Disponibilidade total de lugares")
    print("0) sair")
    
def InserirSala(cinema,sala):
    if sala in cinema:
        return None
    else:
        return cinema.append(sala)
    
def listarCinema(cinema):  
   for s in cinema:
       print(s)

def vendeBilhete(cinema,filme,lugar):
    encontrado = False #para verificção de se o filme existe numa das salas , para evitar que o loop só verifique a ultima
    for s in cinema:
        if s[2] == filme: # verifica se o filme existe dentra da sala
            encontrado = True # encontramos o filme dentro da sala
            if lugar in s[1]: # se o lugar estiver ja dentro da lista de lugares
                    print("Esse lugar já está ocupado")
            else:
                s[1].append(lugar) # se o lugar não estiver dentro da lista de lugares , adiciona
                print(f"Lugar {lugar} vendido para {filme}")
    if not encontrado: # se por acaso o filme não for encontrado depois da lista ter sido percorrida 
        print("Esse filme não está em exibição")

def disponivel(cinema,filme,lugar): # para ver se o lugar está ocupado
    res = True
    for s in cinema:
        if s[2] == filme :
            if lugar in s[1]:
                res = False
    return res
    
def listarDisponibilidade(cinema):
    if not  cinema:
        print("Nenhum filme em exibição") # para verificar  se a lista estiver vazia
        return
    
    for s in cinema[0:]:
        filme = s[2]
        lugares_ocupados = s[1]
        lugares_total = s[0]
        total_disponiveis = lugares_total - len(lugares_ocupados)
        print(f"tem disponivel {total_disponiveis} lugares disponiveis para o {filme}")