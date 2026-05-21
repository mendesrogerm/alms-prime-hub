import os
import streamlit as st

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================
st.set_page_config(page_title="ALMS Prime - Hub Central", layout="centered", page_icon="🌐")

# ==========================================
# ESTILIZAÇÃO CSS
# ==========================================
st.markdown("""
<style>
    .hub-title { text-align: center; font-size: 3rem; font-weight: 800; margin-bottom: 0; }
    .hub-subtitle { text-align: center; color: #888; font-size: 1.2rem; margin-bottom: 2rem; }
    .stButton>button { border-radius: 8px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# CABEÇALHO ALMS PRIME (COM LOGO SE EXISTIR)
# ==========================================
if os.path.exists("logo.jpg"):
    col_l1, col_l2, col_l3 = st.columns([1, 2, 1])
    with col_l2:
        st.image("logo.jpg", use_container_width=True)
else:
    st.markdown("<div class='hub-title'>ALMS Prime</div>", unsafe_allow_html=True)

st.markdown("<div class='hub-subtitle'>Hub Central de Aplicações</div>", unsafe_allow_html=True)
st.divider()

# ==========================================
# GRID DE APLICATIVOS
# ==========================================
col1, col2 = st.columns(2)

# --- APP 1: PORTAL CRIPTO ---
with col1:
    with st.container(border=True):
        st.markdown("## 📈 Portal Cripto")
        st.write("Gestão de carteira, análise de ciclos, simulador de cenários e inteligência de mercado em tempo real.")
        st.write("<br>", unsafe_allow_html=True)
        st.link_button("Acessar Portal Cripto", "https://alms-prime-app-dfzulxrffhbjr47qxcuoc5.streamlit.app", type="primary", use_container_width=True)

# --- APP 2: SCOUT DE VÔLEI (EM BREVE) ---
with col2:
    with st.container(border=True):
        st.markdown("## 🏐 Scout de Vôlei")
        st.write("Sistema avançado de estatísticas, mapeamento de quadra e análise de desempenho de atletas.")
        st.write("<br>", unsafe_allow_html=True)
        st.link_button("Em Desenvolvimento 🚧", "https://#", type="secondary", disabled=True, use_container_width=True)

st.write("<br><br>", unsafe_allow_html=True)

# --- APP 3: ALMS ENTERTAINMENT ---
col3, col4 = st.columns(2)
with col3:
    with st.container(border=True):
        st.markdown("## 🎬 Entretenimento")
        st.write("Acesso aos serviços de streaming e painel de clientes da divisão Prime Entertainment.")
        st.write("<br>", unsafe_allow_html=True)
        st.link_button("Em Desenvolvimento 🚧", "https://#", type="secondary", disabled=True, use_container_width=True)
