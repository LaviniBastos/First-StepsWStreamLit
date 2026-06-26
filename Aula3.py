## importando as biblotecas

import numpy as np
import pandas as pd
import streamlit as st 

### Tiulo da página
st.title("Manipulando e trabalhando com gráficos")

## Cabeçalho 

st.header('Gerando e exibindo dados')

## Datframe de exemplo

df = pd.DataFrame(
    np.random.randn(20, 3), # 20 Linhas e 3 colunas de números aleatórios
    columns=['a', 'b', 'c'] # nomes das colunas
)

## Exibindo o Dataframe de forma interativa 

st.subheader('Aqui é um Dataframe gerado aleatóriamente')
st.dataframe(df)

## Gerando Gráficos 
st.subheader('Gráficos simples com dados')
st.line_chart(df) # Gráfico de linha utilizando os dados do dataset aleatório
st.bar_chart(df) # Gráfico de barras


# Gerando os gráficos com um arquivo csv 
st.subheader('Carregando dados de um arquivo CSV')

upload = st.file_uploader(
    label='Escolha um arquivo CSV',
    type='CSV'
)

if upload is not None:
    try:
        # Mostrar um pedaço do arquivo 
        df_upload = pd.read_csv(upload)
        st.success('Arquivo carregado com sucesso')
        st.write('As primeiras linhas do seu arquivo')
        st.dataframe(df_upload.head())
        
        ## Tentar plotar as duas primeirs colunas, se existirem ##
        if df_upload.shape[1] >=2:
            st.subheader('Gráfico das dus primeiras colunas')
            st.line_chart(df_upload.iloc[:, :2])
            st.bar_chart(df_upload.iloc[:, 7:9])
        else:
            st.info('Seu arquivo tem menos de 2 colunas')
        
        
    except Exception as e:
        st.error("Erro ao carregar seu arquivo: {e}. Certifique-se de que é um arquivo CSV")
        
