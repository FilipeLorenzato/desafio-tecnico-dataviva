from typing import List, Dict
from collections import defaultdict
import json # Importado apenas para exibir o resultado final formatado (pretty print)

def agrupar_transacoes(transacoes: List[Dict]) -> Dict:
    """
    Agrupa e soma valores por categoria.
    
    Minha Análise de Complexidade:
    - Tempo: O(N).
    """
    
    # DECISÃO DE DESIGN (defaultdict):
    # Escolhi usar `defaultdict` em vez de um dicionário padrão.
    # O código fica mais limpo e eu aproveito a otimização interna do Python (escrita em C).
    resultado = defaultdict(int)

    for transacao in transacoes:
        categoria = transacao.get("categoria")
        valor = transacao.get("valor", 0)
        
        if categoria:
            resultado[categoria] += valor
            
    return dict(resultado)

if __name__ == "__main__":
    print("\n--- Agrupador de Transacoes ---")
    print("Cadastre as transações uma por uma.")
    print("Digite 'fim' ou 'sair' na Categoria para encerrar e calcular.\n")

    lista_usuario = []

    while True:
        try:
            print(f"--- Transação {len(lista_usuario) + 1} ---")
            categoria = input("Categoria: ").strip()
            
            # Condição de saída
            if not categoria or categoria.lower() in ['fim', 'sair']:
                break
            
            valor_str = input(f"Valor para '{categoria}': ")
            valor = int(valor_str) # Assume inteiros conforme o desafio
            
            # Adiciona à lista
            lista_usuario.append({"categoria": categoria, "valor": valor})
            print(">> Adicionado com sucesso!")
            
        except ValueError:
            print(">> Erro: Digite apenas numeros inteiros no valor.")
            print("-" * 20)
        except KeyboardInterrupt:
            break

    # Só exibe o relatório se houver dados
    if lista_usuario:
        resultado_final = agrupar_transacoes(lista_usuario)
        
        print("\n" + "="*30)
        # json.dumps ajuda a imprimir a estrutura identada e bonita
        print("Entrada:")
        print(json.dumps(lista_usuario, indent=4, ensure_ascii=False))
        
        print("\nSaída:")
        print(json.dumps(resultado_final, indent=4, ensure_ascii=False))
        print("="*30)
    else:
        print("\nNenhuma transação foi registrada.")