## Antes de executar o script, por favor verifique a presença do pacote do streamlit na máquina.
## Caso o pacote não esteja instalado, use o comando 'pip install streamlit' em seu terminal.
## Adicionalmente, para executar este streamlit app, deve-se usar o seguinte comando em seu terminal:
## streamlit run crewai_streamlit.py 

'''Links ùteis
https://docs.crewai.com/en/guides/agents/crafting-effective-agents
https://docs.streamlit.io/
https://docs.streamlit.io/develop/concepts
https://streamlit.io/gallery
'''
#Importação de bibliotecas

import streamlit as st
import os
from crewai import Agent, Task, Crew, Process

#Definição da Chave da API
os.environ["GEMINI_API_KEY"] = "chave-aqui" #"sua-chave-gemini

#Definição do Agent Assistente

assistente = Agent (
            role = "Especialista em Perguntas",
            goal= "Responder perguntas de forma clara e objetiva",
            backstory="Um especialista treinado para responder perguntas sobre qualquer assunto.",
            verbose=True,
            llm= "gemini/gemini-2.0-flash"

)

#Definição de Tarefas
tarefa = Task(
    description="Responda claramente a seguinte pergunta: {pergunta}",
    expected_output="Uma resposta prática e objetiva.",
    agent=assistente
)
#Criação da Crew
crew = Crew(
    agents=[assistente],
    tasks=[tarefa],
    process=Process.sequential,
    manager_llm= "gemini/gemini-2.0-flash"
)

#configurações iniciais da página do Streamlit
st.set_page_config(
    page_title="Alan Gato Frajola App",
    page_icon=":guardsman:",
    layout="wide"
)
st.title("Alan Gato Frajola App")

#Campo de texto
pergunta = st.text_input("Digite sua pergunta:")

##Caso o usuário pressione o botão 'Perguntar', o processo de resposta é iniciado.
if st.button("Perguntar"):
    if pergunta.strip() == "":
        st.warning("Por favor, digite uma pergunta.")
    else:
        with st.spinner("Aguarde enquanto processamos sua pergunta..."):
            try:
                inputs = {"pergunta":pergunta}
                resposta = crew.kickoff(inputs)
                st.success("Resposta gerada com sucesso!")
                st.markdown(resposta)
            except Exception as e:
                st.error(f"Ocorreu um erro: {str(e)}")
 