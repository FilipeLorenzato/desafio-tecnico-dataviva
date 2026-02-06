def valida_parenteses(sequencia: str) -> bool:
    """
    Valida se a sequência de parênteses está bem formada.
    
    Minha Análise de Complexidade:
    - Tempo: O(N).
    - Espaço: O(N).
    """
    mapa_fechamento = {')': '(', '}': '{', ']': '['}
    
    # DECISÃO DE DESIGN (Estrutura de Pilha):
    # Optei por usar uma Pilha (Stack) pois este problema exige uma lógica LIFO.
    pilha = []

    for char in sequencia:
        if char in mapa_fechamento:
            # Robustez: Verifica se a pilha está vazia ou se o topo não corresponde
            if not pilha or pilha.pop() != mapa_fechamento[char]:
                return False
                
        elif char in mapa_fechamento.values():
            pilha.append(char)
            
    # Retorno True apenas se a pilha estiver vazia (tudo que abriu, fechou)
    return len(pilha) == 0

if __name__ == "__main__":
    print("\n--- Validador de Parenteses ---")
    print("Digite a sequencia para validar (Ex: {[()]}).")
    print("Digite 'sair' para encerrar.\n")

    while True:
        try:
            entrada = input("Digite a sequencia: ").strip()
            
            # Condição de saída
            if not entrada or entrada.lower() == 'sair':
                break
            
            eh_valido = valida_parenteses(entrada)
            
            # Formatação de saída clara
            if eh_valido:
                print(f"Resultado: '{entrada}' é valido.")
            else:
                print(f"Resultado: '{entrada}' é INVALIDO.")
            
            print("-" * 30)

        except KeyboardInterrupt:
            break