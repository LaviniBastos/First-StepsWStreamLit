#Importando o streamlit

import streamlit as st

## Titulo da página 
st.title('Helllllo world com stramlitnes')

# Definindo um cabeçalho 
st.header('Mundo steamlit na ativa querida')

## Subcabeçalho 
st.subheader('Vamos aprender tudinho porque não somos obrigadas a nada!')

## Texto comum 
st.write('Esse é um paragrafo') 
st.text('estamos de olho')  # Aqui não conseguimos formatar em nada o texto

## Uando o markdown para formatar os textos mais bonitinhos

st.markdown('''
            Vamos de **explorar** primeiro para depois a gente 
            ir construindo um *sisteminha* bacana e moderno
            
            Lista:
            - item 1
            - item 2
            - item 3
            ''')

