from typing import List, Optional

def encontrar_duplicado(lista: List[int]) -> Optional[int]:
    """
    Identifica o primeiro número duplicado em uma lista.
    
    Minha Análise de Complexidade:
    - Tempo: O(N) -> Linear.
    - Espaço: O(N) -> Pior caso.
    """
    
    # DECISÃO DE DESIGN (Hash Table / Set):
    # Decidi utilizar um Set (conjunto) para rastrear os números vistos.
    # A busca em Set é O(1), tornando o algoritmo linear O(N) e muito mais performático
    # do que usar listas auxiliares (que seria O(N²)).
    numeros_vistos = set()
    
    for numero in lista:
        if numero in numeros_vistos:
            return numero
            
        numeros_vistos.add(numero)
            
    return None

if __name__ == "__main__":
    print("\n--- Encontrar Duplicados ---")
    print("Digite os numeros (Ex: 1 2 3 4 2 5).")
    print("Digite 'sair' para encerrar.\n")

    while True:
        try:
            entrada_raw = input("Digite a lista: ").strip()
            
            # Condição de saída
            if not entrada_raw or entrada_raw.lower() == 'sair':
                break
            
            try:
                # Transforma o texto digitado em lista de inteiros
                # Aceita tanto espaços quanto vírgulas como separador
                lista_numeros = [int(x) for x in entrada_raw.replace(',', ' ').split()]
                
                duplicado = encontrar_duplicado(lista_numeros)
                
                # --- FORMATAÇÃO IGUAL AO GITHUB ---
                print(f"Entrada: {lista_numeros}")
                
                if duplicado is not None:
                    print(f"Saída: {duplicado}")
                else:
                    print("Saída: null") # Ou mensagem indicando que não há duplicados
                    
            except ValueError:
                print("Erro: Digite apenas numeros inteiros.")
            
            print("-" * 30)

        except KeyboardInterrupt:
            break