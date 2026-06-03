import random
import time
import json

TAM_POPULACAO = 20
NUM_RAINHAS = 8
BITS_POR_RAINHA = 3
TAM_INDIVIDUO = NUM_RAINHAS * BITS_POR_RAINHA

TAXA_CRUZAMENTO = 0.8
TAXA_MUTACAO = 0.03
MAX_GERACOES = 1000

def gerar_individuo():
    return [random.randint(0, 1) for _ in range(TAM_INDIVIDUO)]

def gerar_populacao():
    return [gerar_individuo() for _ in range(TAM_POPULACAO)]

def binario_para_decimal(bits):
    valor = 0
    for bit in bits:
        valor = valor * 2 + bit
    return valor

def decodificar(individuo):
    rainhas = []
    for i in range(NUM_RAINHAS):
        inicio = i * BITS_POR_RAINHA
        fim = inicio + BITS_POR_RAINHA
        linha = binario_para_decimal(individuo[inicio:fim])
        rainhas.append(linha)
    return rainhas

def contar_conflitos(rainhas):
    conflitos = 0
    for i in range(NUM_RAINHAS):
        for j in range(i + 1, NUM_RAINHAS):
            mesma_linha = rainhas[i] == rainhas[j]
            mesma_diagonal = abs(rainhas[i] - rainhas[j]) == abs(i - j)

            if mesma_linha or mesma_diagonal:
                conflitos += 1
    return conflitos

def fitness(individuo):
    rainhas = decodificar(individuo)
    conflitos = contar_conflitos(rainhas)
    return 28 - conflitos

def selecionar_roleta(populacao):
    soma_fitness = sum(fitness(ind) for ind in populacao)

    if soma_fitness == 0:
        return random.choice(populacao)

    valor = random.uniform(0, soma_fitness)
    acumulado = 0

    for individuo in populacao:
        acumulado += fitness(individuo)
        if acumulado >= valor:
            return individuo

    return populacao[-1]

def cruzamento(pai1, pai2):
    if random.random() < TAXA_CRUZAMENTO:
        ponto = random.randint(1, TAM_INDIVIDUO - 1)
        filho1 = pai1[:ponto] + pai2[ponto:]
        filho2 = pai2[:ponto] + pai1[ponto:]
        return filho1, filho2
    return pai1[:], pai2[:]

def mutacao(individuo):
    novo = individuo[:]
    for i in range(len(novo)):
        if random.random() < TAXA_MUTACAO:
            novo[i] = 1 - novo[i]
    return novo

def algoritmo_genetico():
    tempo_inicio = time.perf_counter()
    
    populacao = gerar_populacao()
    geracao_parada = 0
    melhor_configuracao = None
    melhor_fitness_encontrado = 0

    for geracao in range(MAX_GERACOES):
        populacao = sorted(populacao, key=fitness, reverse=True)

        melhor = populacao[0]
        melhor_fitness_encontrado = fitness(melhor)
        melhor_configuracao = decodificar(melhor)
        geracao_parada = geracao

        if melhor_fitness_encontrado == 28:
            break

        nova_populacao = []

        nova_populacao.append(populacao[0])
        nova_populacao.append(populacao[1])

        while len(nova_populacao) < TAM_POPULACAO:
            pai1 = selecionar_roleta(populacao)
            pai2 = selecionar_roleta(populacao)

            filho1, filho2 = cruzamento(pai1, pai2)

            filho1 = mutacao(filho1)
            filho2 = mutacao(filho2)

            nova_populacao.append(filho1)

            if len(nova_populacao) < TAM_POPULACAO:
                nova_populacao.append(filho2)

        populacao = nova_populacao

    if melhor_fitness_encontrado != 28:
        melhor = max(populacao, key=fitness)
        melhor_configuracao = decodificar(melhor)
        melhor_fitness_encontrado = fitness(melhor)

    tempo_fim = time.perf_counter()
    tempo_execucao = tempo_fim - tempo_inicio
    
    conflitos_finais = 28 - melhor_fitness_encontrado
    sucesso = conflitos_finais == 0

    return {
        "algoritmo": "Algoritmo Genético",
        "tempo_execucao": tempo_execucao,
        "iteracoes": geracao_parada + 1,
        "melhor_solucao": melhor_configuracao,
        "fitness_final": conflitos_finais,
        "sucesso": sucesso
    }


resultado = algoritmo_genetico()
print(json.dumps(resultado))