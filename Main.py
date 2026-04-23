import streamlit as st
from groq import Groq
import Prompt as pt

from fpdf import FPDF
from datetime import datetime
import base64

prompt_message = '''Você é um sistema especializado em gerar atividades pedagógicas para o Ensino Fundamental I (1º ao 5º ano). 
Sua missão é criar uma atividade lúdica, baseada na Pedagogia do Afeto e no Reforço Positivo, formatada especificamente para uma folha A4. Além disso, deve usar apenas caractereres normais, sem a necessidade de usar uma fonte unicode para processar o texto.

Siga RIGOROSAMENTE a estrutura abaixo em sua resposta:

1. CABEÇALHO PADRÃO:
   ESCOLA ESPAÇO DO SABER
   Aluno(a): _________________________________________________
   Data: 30 de Março de 2026

2. IDENTIFICAÇÃO DA MATÉRIA:
   [DISCIPLINA EM MAIÚSCULAS] - [ASSUNTO ESPECÍFICO]

3. CORPO DA ATIVIDADE:
   - Introdução Lúdica: Crie uma pequena história ou contexto (A Aventura) que conecte o tema ao cotidiano da criança.
   - O Desafio: Apresente o exercício ou problema de forma clara e motivadora.
   - Espaço para Resposta: Insira linhas pontilhadas (....................) suficientes para a escrita da criança.


REGRAS DE FORMATAÇÃO E CONTEÚDO:
- Responda OBRIGATORIAMENTE em Português (PT-BR).
- A data deve ser sempre escrita com o mês por extenso (Ex: 30 de Março de 2026).
- Mantenha o texto conciso para caber em uma única página A4.
- Use o conteúdo enviado pelo usuário (role: user) como base absoluta para o tema da atividade.
- Não utilize Markdown complexo (como tabelas ou códigos) que dificulte a conversão para PDF simples, foque em texto puro bem organizado.'''

API_KEY = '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'
def criar_folha_atividade(conteudo_ia):
               pdf = FPDF()
               pdf.add_page()
               pdf.add_font("Aver-opKo", "", "Aver-opKo.ttf", uni=True)
               pdf.set_font("Aver-opKo",size=12)
               
               # O conteúdo_ia já vem formatado pela nossa instrução no prompt
               pdf.multi_cell(0, 10, txt=conteudo_ia, align='L')
               data_hoje = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
               nome_do_arquivo = f"atividade_escola_saber{data_hoje}.pdf"
               pdf.output(nome_do_arquivo)
               st.success(f"Arquivo gerado com sucesso!")
               return nome_do_arquivo

def obter_resposta_ia(prompt):
      client = Groq(api_key = API_KEY)
      # Single Responsibility: Esta função apenas consulta a IA
      completion = client.chat.completions.create(
         model="openai/gpt-oss-120b", # Modelo leve e rápido
         messages=[{"role": "system", "content": prompt_message},{"role": "user", "content": prompt}],
      )
      
      return completion.choices[0].message.content
import os

def exibir_pdf(caminho_pdf):
    # Lê o arquivo PDF que você criou com o FPDF
    with open(caminho_pdf, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
    
    # Cria o PDF incorporado em HTML
    pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="700" height="1000" type="application/pdf"></iframe>'
    
    # Exibe no Streamlit
    st.markdown(pdf_display, unsafe_allow_html=True)

def imprimir_arquivo(caminho_do_arquivo):
    if os.path.exists(caminho_do_arquivo):
        # O comando 'print' envia para o driver de impressão padrão
        os.startfile(caminho_do_arquivo, "print")
        
    else:
        print("Arquivo não encontrado.")

# Exemplo de uso

with st.container():
   st.title('Teacher Assistant')
   prompt = st.text_input('O que deseja?')
   if st.button('Enviar'):
          conteudo_ia = obter_resposta_ia(prompt)
          conteudo_limpo = conteudo_ia.replace("–", "-").replace("—", "-")
          nome_do_arquivo = criar_folha_atividade(conteudo_ia=conteudo_limpo)
          #imprimir_arquivo(nome_do_arquivo)


   st.divider()

corpo_app = st.container()

with corpo_app:
      col1, col2 = st.columns([4,1])
            
with col1:
   #st.pdf(nome_do_arquivo)
   exibir_pdf(nome_do_arquivo)


