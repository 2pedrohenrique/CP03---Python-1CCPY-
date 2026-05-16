# Código CP03
temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]

sala_com_maior_registro_critico = 0
maior_registro_critico = 0

for sala in range(len(temperaturas)):
    print(f"Sala {sala + 1}") # +1 pq o indice começa em 0

    media = 0
    registros_criticos = 0 #temperatura maior ou igual a 33

    for temperatura in temperaturas[sala]:
        media += temperatura # soma todos p após a soma dividir pela quantidade 
        if temperatura >= 33:
            registros_criticos += 1

    media = media/len(temperaturas)

    if registros_criticos > maior_registro_critico:
        maior_registro_critico = registros_criticos
        sala_com_maior_registro_critico = sala + 1 # +1 pq o indice começa em 0
    
    print(f"Média: {media}")
    print(f"Registros críticos: {registros_criticos}")
    print("") #somente p/ espaçamento

print(f"Sala com maior risco: Sala {sala_com_maior_registro_critico}")
