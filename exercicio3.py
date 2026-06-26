## importando as biblotecas

import numpy as np
import pandas as pd
import streamlit as st 

### Tiulo da página
st.title("Exercicio da aula 03")

## Cabeçalho 

st.header('Gerando e exibindo dados')

# Gerando os gráficos com um arquivo csv 
st.subheader('Carregando dados de um arquivo CSV')

## Cmpo para enviar um arquivo 

upload = st.file_uploader(
    label='Escolha um arquivo CSV',
    type='CSV'
)

## Verifica se o arquivo foi enviado 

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
        