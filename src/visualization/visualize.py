import pandas as pd
import matplotlib.pyplot as plt


# lendo o arquivo csv com dados dos filmes e seus prêmios/indicações
df_oscar = pd.read_csv('the_oscar.csv')

# exibindo todas as linhas do DataFrame para inspeção completa
pd.set_option('display.max_rows', None)
print(df_oscar)

# separando o DataFrame em dois grupos: vencedores e indicados
df_vencedores = df_oscar[df_oscar['winner'] == True]
df_indicados = df_oscar[df_oscar['winner'] == False]

# selecionando os 20 filmes vencedores com a maior bilheteria
df_vencedores_top20 = df_vencedores.nlargest(20, 'boxoffice')
# selecionando os 20 filmes indicados (não-vencedores) com a maior bilheteria
df_indicados_top20 = df_indicados.nlargest(20, 'boxoffice')

# calculando a assimetria (skewness) da distribuição da bilheteria para os vencedores
skew_vencedores = df_vencedores['boxoffice'].skew()
# calculando a assimetria (skewness) da distribuição da bilheteria para os indicados
skew_indicados = df_indicados['boxoffice'].skew()

# calculando a correlação entre a variável binária 'winner' e a 'boxoffice'
correlacao = df_oscar[['winner', 'boxoffice']].corr()

# calculando a média da bilheteria para o grupo de vencedores
media_vencedores = df_vencedores['boxoffice'].mean()
# calculando a média da bilheteria para o grupo de indicados
media_indicados = df_indicados['boxoffice'].mean()

# agrupando e calculando a bilheteria média por ano para os vencedores
bilheteria_por_ano_vencedores = df_vencedores.groupby('year_film')[
    'boxoffice'].mean()
# agrupando e calculando a bilheteria média por ano para os indicados
bilheteria_por_ano_indicados = df_indicados.groupby('year_film')[
    'boxoffice'].mean()

# criando um gráfico de barras com os top 20 filmes vencedores por bilheteria
plt.figure(figsize=(12, 6))
plt.bar(df_vencedores_top20['film'],
        df_vencedores_top20['boxoffice'], color='gold')
plt.title('Top 20 filmes vencedores de Oscar com maior bilheteria')
plt.xlabel('Filmes')
plt.ylabel('Bilheteria (em milhões)')
plt.xticks(rotation=90)
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.show()

# criando um gráfico de barras com os top 20 filmes indicados por bilheteria
plt.figure(figsize=(12, 6))
plt.bar(df_indicados_top20['film'],
        df_indicados_top20['boxoffice'], color='limegreen')
plt.title('Top 20 filmes indicados ao Oscar (não-vencedores) com maior bilheteria')
plt.xlabel('Filmes')
plt.ylabel('Bilheteria (em milhões)')
plt.xticks(rotation=90)
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.show()

# criando um gráfico de barras comparando a média da bilheteria
plt.figure(figsize=(8, 6))
cores = ['gold', 'limegreen']
plt.bar(
    ['Vencedores', 'Indicados'],
    [media_vencedores, media_indicados],
    width=0.4,
    color=cores
)
plt.title('Comparação da Bilheteira Média (Vencedores vs. Indicados)')
plt.ylabel('Bilheteria Média (em milhões)')
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.show()

# criando um gráfico de linha para mostrar a tendência da bilheteria média ao longo dos anos
plt.figure(figsize=(12, 6))
plt.plot(
    bilheteria_por_ano_vencedores.index,
    bilheteria_por_ano_vencedores,
    label='Vencedores',
    color='gold',
    marker='o'
)
plt.plot(
    bilheteria_por_ano_indicados.index,
    bilheteria_por_ano_indicados,
    label='Indicados',
    color='limegreen',
    marker='o'
)
plt.title('Evolução da Bilheteria Média Anual (Vencedores vs. Indicados)')
plt.xlabel('Ano do Filme')
plt.ylabel('Bilheteria Média (em milhões)')
plt.ticklabel_format(style='plain', axis='y')
plt.grid(linestyle='--', alpha=0.7)
plt.legend(loc='best')
plt.tight_layout()
plt.show()

# criando um gráfico de pizza para mostrar a proporção de filmes vencedores e indicados no dataset
plt.figure(figsize=(8, 8))
contador = df_oscar['winner'].value_counts()
cores = ['lightcoral', 'lightgreen']
plt.pie(
    contador,
    labels=['Indicados', 'Vencedores'],
    autopct='%1.1f%%',
    colors=cores,
    startangle=90
)
plt.title('Proporção de Filmes Vencedores e Indicados no Dataset')
plt.legend(loc='upper right')
plt.tight_layout()
plt.show()

# exibindo os resultados estatísticos calculados
print('\n--- Resultados Estatísticos ---\n')
print(f'Assimetria (Skew) da bilheteria dos vencedores: {skew_vencedores:.2f}')
print(f'Assimetria (Skew) da bilheteria dos indicados: {skew_indicados:.2f}')
print(f'\nMatriz de Correlação entre Vencer e Bilheteria:\n{correlacao}')
