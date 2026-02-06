def fizz_buzz():
    """
    Imprime números de 1 a 100 aplicando as regras do FizzBuzz.
    
    Minha Análise de Complexidade:
    - Tempo: O(N) -> Percorro o range uma única vez.
    - Espaço: O(1) -> Constante.
    """
    # O range vai até 101 pois o limite superior em Python é exclusivo.
    for numero in range(1, 101):
        
        # DECISÃO DE DESIGN:
        # Optei por verificar a divisibilidade por 15 (3 * 5) primeiro.
        # Fiz isso porque é matematicamente mais eficiente do que verificar duas
        # condições booleanas separadas (x % 3 and x % 5) a cada iteração.
        # Isso economiza ciclos de CPU dentro do loop.
        if numero % 15 == 0:
            print("FizzBuzz")
            
        elif numero % 3 == 0:
            print("Fizz")
            
        elif numero % 5 == 0:
            print("Buzz")
            
        else:
            # Optei por imprimir diretamente em vez de acumular em uma lista.
            # Fiz isso para manter a Complexidade de Espaço em O(1).
            # Se eu guardasse tudo em uma lista, o consumo de memória cresceria 
            # linearmente com a entrada (O(N)), o que seria desnecessário aqui.
            print(numero)

if __name__ == "__main__":
    fizz_buzz()