import streamlit as st

# --- Configuracao da Pagina ---
st.set_page_config(
    page_title="Curso de Streamlit: Sites em Python",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- Hero Section (Banner Principal) ---
with st.container(border=True):
    st.title("Curso de Streamlit: Como Criar Sites em Python 🐍")
    st.write(
        "### Transforme seus scripts Python em aplicativos web elegantes e funcionais com facilidade, sem precisar de HTML, CSS ou JavaScript complexos."
    )

    st.image(
        "https://images.pexels.com/photos/574071/pexels-photo-574071.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
        caption="Desenvolva aplicativos web incriveis com Python e Streamlit",
    )

    st.write("")

    col_hero_cta1, col_hero_cta2, col_hero_cta3 = st.columns([1, 2, 1])
    with col_hero_cta2:
        if st.button("🚀 Quero Comecar Agora!", key="cta_hero", use_container_width=True):
            st.success(
                "🎉 Parabens! Voce deu o primeiro passo! Redirecionando para a pagina de inscricao..."
            )

st.write("---")

# --- Secao: Beneficios ---
st.header("Domine a Criacao de Aplicativos Web com Python ✨")
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.subheader("⚡ Desenvolvimento Rapido")
        st.write("Crie e implemente aplicacoes web funcionais em questao de horas.")

with col2:
    with st.container(border=True):
        st.subheader("🐍 Poder do Python")
        st.write("Utilize todo o vasto ecossistema Python para ciencia de dados e ML.")

with col3:
    with st.container(border=True):
        st.subheader("🖱️ Interatividade Intuitiva")
        st.write("Adicione sliders, botoes e graficos dinamicos com poucas linhas de codigo.")

st.write("---")

# --- Secao: Conteudo Programatico ---
st.header("Conteudo Programatico Completo 📚")
modules = {
    "Modulo 1: Primeiros Passos com Streamlit 🚀": [
        "Instalacao e Configuracao do Ambiente",
        "Estrutura Basica de um App",
        "Ciclo de Vida da Aplicacao",
    ],
    "Modulo 2: Componentes Essenciais da UI 🖼️": [
        "Markdown e Emojis",
        "Trabalhando com Midia",
        "Tabelas e DataFrames",
    ],
    "Modulo 3: Interatividade com Widgets 🛠️": [
        "Inputs de Texto e Numeros",
        "Sliders e Selectboxes",
        "Botoes e File Uploaders",
    ],
    "Modulo 4: Visualizacao de Dados 📊": [
        "Integracao com Plotly e Matplotlib",
        "Dashboards de Alta Performance",
    ],
    "Modulo 5: Estrutura e Performance ⚙️": [
        "Gerenciamento de Estado (Session State)",
        "Otimizacao com Caching",
    ],
    "Modulo 6: Deploy e Boas Praticas 🌐": [
        "Deploy na Streamlit Community Cloud",
        "Dicas para Desenvolvedores",
    ],
}

for module_title, lessons in modules.items():
    with st.expander(f"**{module_title}**"):
        for lesson in lessons:
            st.write(f" ✅ {lesson}")

st.write("---")

# --- Secao: Testemunhos ---
st.header("O Que Nossos Alunos Dizem ✅")
test_col1, test_col2 = st.columns(2)

with test_col1:
    st.info(
        '"Este curso transformou a forma como apresento meus projetos. Super recomendo!" \n\n— **Ana Clara**, *Senior*'
    )

with test_col2:
    st.info(
        '"O Streamlit e simplesmente magico e me sinto confiante para criar meus proprios apps!" \n\n— **Pedro Henrique**, *Junior*'
    )

st.write("---")

# --- Secao: CTA Final ---
st.header("🔥 Pronto para Construir Seus Proximos Apps?")
final_cta_col1, final_cta_col2, final_cta_col3 = st.columns([1, 2, 1])
with final_cta_col2:
    if st.button("🛒 Inscreva-se Agora!", key="cta_bottom", use_container_width=True):
        st.success("✅ Excelente decisao! Redirecionando...")

st.write("---")

# --- Rodape ---
st.write("© 2025 Curso de Streamlit. Todos os direitos reservados.")
st.write("Contato: [contato@streamlitcurso.com](mailto:contato@streamlitcurso.com)")
