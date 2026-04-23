import streamlit as st
from groq import Groq

st.title('Teacher Assistant')

API_KEY = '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'


def obter_resposta_ia(prompt):
    client = Groq(api_key = API_KEY)
    # Single Responsibility: Esta função apenas consulta a IA
    completion = client.chat.completions.create(
        model="llama3-8b-8192", # Modelo leve e rápido
        messages=[{"role": "user", "content": prompt}],
    )
    return completion.choices[0].message.content