import requests
import streamlit as st

def obter_dados_meteorologicos():   
     url = "http://127.0.0.1:8000/v1/forecast"    
     parametros = {        "latitude": -26.4851,        "longitude": -49.0713   ,"temperature_2m": "°C","relative_humidity_2m": "%" }    
     resposta = requests.get(        url,        params=parametros,        timeout=10    )    
     resposta.raise_for_status()    
     dados = resposta.json()    
     condicoes_atuais = dados["current"]  
     condicoes_atuais["time"]
     temperatura = condicoes_atuais["temperature_2m"]
     umidade = condicoes_atuais["relative_humidity_2m"]
     return {    "latitude": -26.4851,        "longitude":  -49.0713   , "temperatura": temperatura,    "umidade_relativa": umidade}
  


obter_dados_meteorologicos()