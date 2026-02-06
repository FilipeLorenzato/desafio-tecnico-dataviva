def verifica_palindromo(palavra: str) -> bool:
    """
    Verifica se uma string é um palíndromo.
    
    Minha Análise de Complexidade:
    - Tempo: O(N) -> Percorro metade da string.
    - Espaço: O(1) -> Constante.
    """
    # Normalização:
    # Converto tudo para minúsculas porque para o computador 'A' é diferente de 'a'.
    palavra = palavra.lower()
    
    # DECISÃO DE DESIGN (Two Pointers):
    # Escolhi utilizar a técnica de dois ponteiros (início e fim) em vez de 
    # inverter a string, garantindo Complexidade de Espaço O(1).
    inicio = 0
    fim = len(palavra) - 1
    
    while inicio < fim:
        if palavra[inicio] != palavra[fim]:
            return False # Fail Fast
            
        inicio += 1
        fim -= 1
        
    return True

if __name__ == "__main__":
    print("\n--- Verificador de Palíndromo ---")
    print("Digite 'sair' para encerrar o programa.\n")

    while True:
        try:
            entrada = input("Digite uma palavra: ").strip()
            
            # Condição de saída
            if not entrada or entrada.lower() == 'sair':
                break
            
            is_palindromo = verifica_palindromo(entrada)
            
            if is_palindromo:
                print(f"Resultado: '{entrada}' e um palindromo.")
            else:
                print(f"Resultado: '{entrada}' NAO e um palindromo.")
            
            print("-" * 30)
            
        except KeyboardInterrupt:
            break