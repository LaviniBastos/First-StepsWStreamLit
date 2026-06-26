## Importando o streamlit 
import streamlit as st

# Titulo da página
st.title(' Basic Calculator')

## Campo do primeiro número
num1 = st.number_input(label='Digite o primeiro número', format='%0f')

## Campo do segundo numero
num2 = st.number_input(label='Digite o segundo número', format='%0f')


## Colunas 
colunas = st.columns(4)

## Botão de soma

with colunas[0]:
    if st.button(label='Soma', use_container_width=True):
        resultado = num1 + num2
        st.write(f'O Resultado é: {resultado}')

## Botão de subtrair

with colunas[1]:
    if st.button(label='Substração', use_container_width=True):
        resultado = num1 - num2
        st.write(f'O Resultado é: {resultado}')
        
## Botão de Multiplicar

with colunas[2]:
    if st.button(label='Multiplicação', use_container_width=True):
        resultado = num1 * num2
        st.write(f'O Resultado é: {resultado}')
        
## Botão de divisão

with colunas[3]:
    if st.button(label='Divisão', use_container_width=True):
        resultado = num1 / num2
        st.write(f'O Resultado é: {resultado}')