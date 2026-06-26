#Importando o streamlit

import streamlit as st

## Titulo da página 
st.title('Bem vindes')

# Definindo um cabeçalho 
st.header('Eu sou a Lavini ✨')

## Subcabeçalho 
st.subheader('E estou bastante animada em criar algumas visualizações e aplicações de DADOS com o streamlit!')

## Texto comum 
st.write('Sou formada em Segurança da Informação') 
st.text('Adoro Tech e tenho diversos interesses nessa área, tenho estudado bastante a fundo as seguintes áreas:')  # Aqui não conseguimos formatar em nada o texto 

## Uando o markdown para formatar os textos mais bonitinhos

st.markdown('''
            - Data Analytics;
            - Machine Learning;
            - Governança De TI
            
            Quero me aprofundar cada vez mais, seguindo o meu ritmo e tentando não enlouquecer com toda essa transição e adaptação da *ERA da IA* 🤖
            
            ''')


