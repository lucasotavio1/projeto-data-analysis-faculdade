
<h3 align="left">objetivo</h3>
<p>
  o objetivo deste projeto é realizar uma análise estatística de um conjunto de dados escolhido, utilizando as bibliotecas pandas e matplotlib. o projeto envolve os seguintes passos:

  - escolher um conjunto de dados de um portal de dados abertos (exemplo: <a href="https://dados.gov.br" target="_blank">dados.gov.br</a> ou <a href="https://www.kaggle.com" target="_blank">kaggle</a>).
  - apresentar o conjunto de dados escolhido, destacando os campos e o universo de aplicação.
  - levantar uma hipótese de investigação e apresentar as estatísticas descritivas dos dados.
  - realizar e apresentar duas análises estatísticas, justificando sua relevância para o conjunto de dados.
  - gerar pelo menos 5 gráficos para ilustrar a análise estatística.
  - calcular e apresentar o skewness.
  - apresentar considerações finais, verificando se a hipótese foi confirmada ou negada com base nas análises realizadas.
</p>

<h3 align="left">descrição do projeto</h3>
<p> 
  nesse projeto, foi escolhido o conjunto de dados "the oscar award", disponível na plataforma: <a href="https://www.kaggle.com/datasets/unanimad/the-oscar-award/data" target="_blank">kaggle</a>. a partir desse conjunto de dados, foi levantada a hipótese de que <strong>filmes com maior bilheteria têm mais chances de vencer o oscar de melhor filme do que aqueles com menor bilheteria</strong>. para verificar essa hipótese, os dados foram filtrados e modificados. seguido de diversas análises estatísticas, conseguimos observar comportamentos interessantes e investigar melhor a hipótese, que acabou sendo negada.
  as etapas incluiram:
  
  - exploração do conjunto de dados
  - estatísticas descritivas
  - análises estatísticas
  - visualização
  - conclusão
</p>

<h3 align="left">estrutura do projeto</h3>
  
```
|-- data
|   |-- 01_raw
|   |   `-- the_oscar_award.csv
|   `-- 02_interim
|       `-- the_oscar.csv
|
|-- reports
|   `-- figures
|       |-- top_vencedores_bilheteria.png
|       |-- top_indicados_bilheteria.png
|       |-- media_comparativa.png
|       |-- evolucao_anual.png
|       `-- proporcao_ganhadores.png
|
|-- src
|   |-- __init__.py
|   |-- data
|   |   `-- make_dataset.py
|   `-- visualization
|       `-- visualize.py
|
|-- LICENSE
|-- README.md
|-- requirements.txt
```

<hr>

<h3 align="left">autor</h3>

feito com o ❤️ por Lucas Otávio e [@LuHenRe](github.com/LuHenRe)


