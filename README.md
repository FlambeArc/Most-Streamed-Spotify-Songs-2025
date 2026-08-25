# 🎵 Dashboard ETL - Most Streamed Spotify 2025

## Sobre o projeto

Este é um projeto de Engenharia de Dados com foco na construção de um fluxo ETL em lote (Batch).

O objetivo foi trabalhar com um conjunto de dados contendo as músicas mais reproduzidas do Spotify em 2025, realizando a extração, validação, tratamento e transformação dos dados antes de disponibilizá-los em formato Parquet.

Após o processo de ETL, foi desenvolvido um dashboard interativo utilizando Python e Streamlit para explorar e analisar os dados.

---

## Tecnologias utilizadas

- Python
- Pandas
- PyArrow
- Streamlit
- Pathlib
- Parquet

---

## Fluxo do projeto

O projeto segue um processo de ETL em lote (Batch):

1. Extração dos dados (CSV)
2. Validação e análise da qualidade dos dados
3. Identificação de valores nulos e registros duplicados
4. Validação das regras de negócio
5. Transformação e criação de novas métricas
6. Exportação dos dados tratados para Parquet
7. Visualização dos dados em um dashboard com Streamlit

---

## Funcionalidades

O dashboard permite:

- Filtrar músicas por faixa de ranking;
- Filtrar por artista;
- Filtrar por tipo de artista;
- Visualizar métricas gerais;
- Analisar dados por:
  - Músicas;
  - Artistas;
  - Solo vs Colaboração.

Também foram criadas métricas e informações derivadas como:

- Diferença entre ranking geral e ranking diário;
- Categoria do ranking;
- Tipo de artista (Solo ou Collaboration);
- Percentual de participação nos streams diários;
- Total de músicas por artista;
- Total de streams por artista;
- Média de streams;
- Média de streams diários.

---

## Data Quality

Durante o processo de tratamento foram realizadas algumas validações para garantir a qualidade dos dados.

Foram verificadas:

- Valores nulos;
- Linhas completamente duplicadas;
- Duplicações por música e artista;
- Valores dentro dos limites esperados;
- Rankings válidos;
- Quantidade válida de artistas;
- Streams totais e diários;
- Percentual de participação nos streams.

A coluna `wrapped_global_top10_rank` possui valores nulos porque representa apenas as músicas que estão entre as 10 primeiras posições do Spotify Wrapped Global. Dessa forma, esses valores nulos possuem significado dentro do conjunto de dados e foram mantidos.

Também foram encontrados registros com a mesma combinação de música e artista. Entretanto, esses registros possuem posições diferentes no ranking e métricas de streams diferentes, portanto foram mantidos por não representarem duplicatas exatas.

---

## Transformações

Durante o processo de transformação foram criadas novas colunas para facilitar a análise dos dados.

### `rank_difference`

Representa a diferença entre o ranking geral da música e seu ranking de streams diários.

### `rank_category`

Classifica as músicas de acordo com sua posição no ranking:

- Top 10
- 11-50
- 51-100
- 101-250
- 251-500
- 501-730

### `artist_type`

Classifica as músicas em:

- Solo
- Collaboration

### `daily_stream_share_pct`

O valor original de participação dos streams foi convertido de proporção para percentual.

---

## Armazenamento

Após o tratamento e transformação, os dados são armazenados em formato **Parquet**.

O arquivo final é:

```text
data/output/most_streamed_spotify_2025.parquet
```
Também é realizada uma validação após a exportação para garantir que o arquivo Parquet possui a mesma quantidade de registros esperada.

Resultado:

```text
Registros no Parquet: 730
Registros esperados: 730
Match: OK
```

---

## Como executar

Instale as dependências:

```bash
pip install pandas pyarrow streamlit
```

Depois execute o dashboard:

```bash
streamlit run app.py
```

---

## Aprendizados

Durante este projeto pratiquei conceitos importantes como:

- Construção de um pipeline ETL em lote;
- Manipulação de dados com Pandas;
- Limpeza e validação de dados;
- Identificação de valores nulos;
- Identificação e análise de duplicidades;
- Aplicação de regras de negócio;
- Criação de métricas derivadas;
- Uso do `groupby` e `agg`;
- Exportação e leitura de arquivos Parquet;
- Uso do PyArrow;
- Uso do Pathlib;
- Cache de dados com Streamlit;
- Construção de filtros interativos;
- Construção de dashboards com Streamlit;
- Criação de visualizações e tabelas para análise dos dados.
