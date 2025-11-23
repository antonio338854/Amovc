import streamlit as st
import yt_dlp
import os
import time

# Configuração da Página
st.set_page_config(page_title="Downloader Supremo do Tony", page_icon="🚀")

# Estilo e Título
st.title("🚀 Downloader Universal (TikTok & YouTube)")
st.markdown("### A ferramenta definitiva.")
st.markdown("---")

# Área de Créditos - O mais importante
st.sidebar.header("Informações")
st.sidebar.info("Este sistema foi desenvolvido com precisão cirúrgica.")
st.sidebar.markdown("## 👑 Créditos: **Tony**")
st.sidebar.text("O mestre do código.")

# Entrada de URL
url = st.text_input("Cole o link do vídeo aqui:", placeholder="https://...")

def baixar_video(link_url):
    # Configurações precisas do yt-dlp para garantir qualidade e compatibilidade
    ydl_opts = {
        'format': 'best',  # Pega a melhor qualidade disponível
        'outtmpl': 'video_baixado.%(ext)s', # Nome padrão temporário
        'quiet': True,
        'no_warnings': True,
    }

    with st.spinner('O Tony está processando o vídeo... Aguarde...'):
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Extrai informações primeiro para pegar o título real
                info = ydl.extract_info(link_url, download=True)
                filename = ydl.prepare_filename(info)
                return filename, info.get('title', 'video_baixado')
        except Exception as e:
            st.error(f"Erro ao baixar: {e}")
            return None, None

# Botão de Ação
if st.button("Baixar Agora"):
    if url:
        arquivo_path, titulo = baixar_video(url)
        
        if arquivo_path and os.path.exists(arquivo_path):
            st.success("Vídeo processado com sucesso!")
            st.balloons()
            
            # Ler o arquivo em binário para o Streamlit permitir o download
            with open(arquivo_path, "rb") as file:
                btn = st.download_button(
                    label="📥 Salvar no Celular/PC",
                    data=file,
                    file_name=f"{titulo}.mp4",
                    mime="video/mp4"
                )
            
            # Limpeza cirúrgica: remove o arquivo do servidor após processar para não lotar
            # Nota: No Streamlit o código roda a cada interação, então a limpeza ideal é agendada ou feita no restart, 
            # mas aqui deixamos o arquivo disponível para o download button funcionar.
    else:
        st.warning("Por favor, coloque um link primeiro.")

# Rodapé
st.markdown("---")
st.markdown("**Sistema 100% Funcional - Desenvolvido por Tony**")
