import time
import json
from random import choice

def verificar_conflitos(rainhas):
    conflitos = 0
    tamanho = len(rainhas)

    for col1 in range(tamanho):
        for col2 in range(col1 + 1, tamanho):
            lin1 = rainhas[col1]
            lin2 = rainhas[col2]
            
            mesma_linha = lin1 == lin2
            mesma_diagonal = abs(lin1 - lin2) == abs(col1 - col2)

            if mesma_linha or mesma_diagonal:
                conflitos += 1

    return conflitos

def construir_solucao_inicial(alpha=0.3):
    rainhas = []

    for coluna in range(8):
        candidatos = []

        for linha in range(8):
            solucao_teste = rainhas + [linha]
            conflitos = verificar_conflitos(solucao_teste)
            candidatos.append((linha, conflitos))

        menor = min(c[1] for c in candidatos)
        maior = max(c[1] for c in candidatos)

        limite = menor + alpha * (maior - menor)

        rcl = [
            linha
            for linha, conflitos in candidatos
            if conflitos <= limite
        ]

        linha_escolhida = choice(rcl)
        rainhas.append(linha_escolhida)

    return rainhas

def hill_climbing(rainhas_inicial, limite):
    atual = list(rainhas_inicial)
    conflitos_atual = verificar_conflitos(atual)
    iteracoes = 0
    
    while conflitos_atual > 0 and iteracoes < limite:
        iteracoes += 1
        melhor_vizinho = None
        melhor_conflito_vizinho = conflitos_atual
        
        for i in range(8):
            original_row = atual[i]
            for j in range(8):
                if j == original_row:
                    continue
                
                vizinho = list(atual)
                vizinho[i] = j
                conflitos_v = verificar_conflitos(vizinho)
                
                if conflitos_v < melhor_conflito_vizinho:
                    melhor_conflito_vizinho = conflitos_v
                    melhor_vizinho = vizinho
        
        if melhor_vizinho is None:
            break
            
        atual = melhor_vizinho
        conflitos_atual = melhor_conflito_vizinho
        
    return atual, conflitos_atual, iteracoes

def grasp(max_iteracoes=1000, alpha=0.3):
    tempo_inicio = time.perf_counter() 
    
    melhor_solucao = None
    melhor_conflitos = float("inf")
    iteracoes_todos_hill = 0 
    
    for i in range(max_iteracoes):
        solucao = construir_solucao_inicial(alpha)
        solucao, _, iteracoes_1_hill = hill_climbing(solucao, 100)
        iteracoes_todos_hill += iteracoes_1_hill
        conflitos = verificar_conflitos(solucao)

        if conflitos < melhor_conflitos:
            melhor_solucao = solucao
            melhor_conflitos = conflitos

        if melhor_conflitos == 0:
            break

    tempo_fim = time.perf_counter() 
    tempo_execucao = tempo_fim - tempo_inicio
    sucesso = melhor_conflitos == 0

    return {
        "algoritmo": "GRASP",
        "tempo_execucao": tempo_execucao,
        "iteracoes": i + 1, 
        "melhor_solucao": melhor_solucao,
        "fitness_final": melhor_conflitos,
        "sucesso": sucesso
    }


resultado = grasp()
print(json.dumps(resultado))