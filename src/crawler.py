import yt_dlp

def coletar_youtube_titulos(url_canal, limite=10):
    try:
        ydl_opts = {
            'quiet': True,
            'extract_flat': True,
            'force_generic_extractor': False,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url_canal, download=False)
            entradas = info.get('entries', [])
            titulos = [e['title'] for e in entradas if 'title' in e][:limite]
        return titulos
    except Exception as e:
        print(f"❌ Erro ao coletar vídeos: {e}")
        return []
