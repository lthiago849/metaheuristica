import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('resultados_metaheuristicas.csv')

if df['sucesso'].dtype == object:
    df['sucesso'] = df['sucesso'].astype(str).str.lower() == 'true'

# Calcular as Métricas (Tabela)
metrics = df.groupby('algoritmo').agg(
    Media_Tempo_Execucao=('tempo_execucao', 'mean'),
    Desvio_Padrao_Tempo=('tempo_execucao', 'std'),
    Media_Iteracoes=('iteracoes', 'mean'),
    Desvio_Padrao_Iteracoes=('iteracoes', 'std'),
    Taxa_Sucesso_Perc=('sucesso', lambda x: x.mean() * 100),
    Media_Fitness=('fitness_final', 'mean')
).reset_index()

print("--- Tabela de Métricas ---")
print(metrics)

# Gerar os Gráficos
sns.set_theme(style="whitegrid")

# Gráfico 1: Boxplot - Tempo de Execução
plt.figure(figsize=(8, 6))
sns.boxplot(x='algoritmo', y='tempo_execucao', data=df, hue='algoritmo', palette='Set2')
plt.title('Comparação do Tempo de Execução', fontsize=14)
plt.ylabel('Tempo de Execução (s)', fontsize=12)
plt.xlabel('Algoritmo', fontsize=12)
plt.tight_layout()
plt.savefig('grafico_tempo_execucao.png', dpi=300)
plt.close()

# Gráfico 2: Boxplot - Iterações / Gerações
plt.figure(figsize=(8, 6))
sns.boxplot(x='algoritmo', y='iteracoes', data=df, hue='algoritmo', palette='Set1')
plt.title('Comparação do Número de Iterações / Gerações', fontsize=14)
plt.ylabel('Iterações / Gerações', fontsize=12)
plt.xlabel('Algoritmo', fontsize=12)
plt.tight_layout()
plt.savefig('grafico_iteracoes.png', dpi=300)
plt.close()

# Gráfico 3: Gráfico de Barras - Taxa de Sucesso
plt.figure(figsize=(8, 6))
ax = sns.barplot(x='algoritmo', y='Taxa_Sucesso_Perc', data=metrics, hue='algoritmo', palette='Pastel1')
plt.title('Taxa de Sucesso (%)', fontsize=14)
plt.ylabel('Sucesso (%)', fontsize=12)
plt.xlabel('Algoritmo', fontsize=12)
plt.ylim(0, 110)
for i, v in enumerate(metrics['Taxa_Sucesso_Perc']):
    ax.text(i, v + 2, f"{v:.1f}%", color='black', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('grafico_sucesso.png', dpi=300)
plt.close()

# Gráfico 4: Boxplot - Fitness Final
plt.figure(figsize=(8, 6))
sns.boxplot(x='algoritmo', y='fitness_final', data=df, hue='algoritmo', palette='Set3')
plt.title('Distribuição do Fitness Final (Conflitos)', fontsize=14)
plt.ylabel('Número de Conflitos (Menor é melhor)', fontsize=12)
plt.xlabel('Algoritmo', fontsize=12)
plt.tight_layout()
plt.savefig('grafico_fitness.png', dpi=300)
plt.close()

print("\nAnálise concluída e gráficos salvos!")