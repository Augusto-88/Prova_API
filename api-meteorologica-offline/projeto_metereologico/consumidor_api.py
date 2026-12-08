#Importando bibliotecas
import requests
import streamlit as st

#Definindo a função central
def obter_dados_meteorologicos():   
     url = "http://127.0.0.1:8000/v1/forecast"   # url central 
     parametros = {        "latitude": -26.4851,        "longitude": -49.0713   ,"temperature_2m": "°C","relative_humidity_2m": "%" }    #definição de parâmetros
     resposta = requests.get(        url,        params=parametros,        timeout=10    )    
     resposta.raise_for_status()    
     dados = resposta.json()    
     condicoes_atuais = dados["current"]  
     condicoes_atuais["time"]
     temperatura = condicoes_atuais["temperature_2m"]
     umidade = condicoes_atuais["relative_humidity_2m"]
     return {    "latitude": -26.4851,        "longitude":  -49.0713   , "temperatura": temperatura,    "umidade_relativa": umidade} # mostrando as variaveis no front end
  


obter_dados_meteorologicos() #Chamando a Função