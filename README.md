# Teacher Assistant 🎓

Uma aplicação Streamlit que gera automaticamente atividades pedagógicas lúdicas para o Ensino Fundamental I (1º ao 5º ano), baseadas na Pedagogia do Afeto e no Reforço Positivo.

## Características

- ✨ Geração de atividades personalizadas usando IA (Groq)
- 📄 Exportação automática em PDF formatado para folha A4
- 🎯 Estrutura pedagógica clara e intuitiva
- 💬 Interface simples e amigável

## Requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/teacher_assistente.git
cd teacher_assistente
```

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Configure sua chave de API Groq:
   - Crie um arquivo `.env` na raiz do projeto
   - Adicione sua chave: `GROQ_API_KEY=sua_chave_aqui`
   - Obtenha uma chave em: https://console.groq.com

## Como Usar

1. Inicie a aplicação:
```bash
streamlit run Main.py
```

2. Abra seu navegador em `http://localhost:8501`

3. Digite o tema/assunto da atividade que deseja gerar

4. Clique em "Enviar" e a atividade será gerada em PDF

## Estrutura do Projeto

```
teacher_assistente/
├── Main.py              # Arquivo principal da aplicação
├── Prompt.py            # Definições de prompts
├── requirements.txt     # Dependências do projeto
├── .gitignore          # Arquivos ignorados pelo Git
└── README.md           # Este arquivo
```

## Configuração de Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com:

```
GROQ_API_KEY=sua_chave_de_api_aqui
```

## Dependências

- **Streamlit**: Framework para criar aplicações web em Python
- **Groq**: Cliente para acessar a API Groq
- **fpdf2**: Gerador de arquivos PDF

## Licença

Consulte o arquivo de licença da fonte utilizada.

## Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para fazer um fork e enviar pull requests.

## Contato

Dúvidas ou sugestões? Abra uma issue no repositório!
