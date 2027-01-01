# Fluxo Detalhado do Rabbit Hole Crawler

## 1. Entrada do Usuário
- O usuário executa o script principal (`main.py`).
- É solicitado que informe a URL do canal do YouTube.

## 2. Coleta de Títulos
- O módulo `crawler.py` utiliza a biblioteca `yt-dlp` para acessar o canal e extrair os títulos dos vídeos.
- O endereço de um canal traz abas (vídeos, ao vivo, shorts). Os títulos vêm de dentro delas, nessa ordem, até o limite.
- Limite padrão: 10 títulos (pode ser ajustado no código).
- Se o canal não abrir ou não tiver títulos, o programa encerra com uma mensagem de erro.

## 3. Classificação dos Títulos
- O módulo `classifier_local.py` recebe os títulos e utiliza o Ollama (modelo local, ex: `mistral`) para classificar cada título em um tema principal.
- Para cada título, é gerado um prompt e enviado à API local do Ollama, que obriga o modelo a responder em JSON.
- Se o modelo falhar em algum título, o programa explica o motivo e não grava nada.
- O resultado é uma lista de dicionários com o conteúdo e o tema classificado.

## 4. Agrupamento Semântico
- O módulo `embedder.py` utiliza o modelo `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` para gerar embeddings dos temas.
- Utiliza FAISS para calcular similaridade entre os temas e agrupar por proximidade semântica.
- Para cada tema, são identificados até dois temas diferentes dele e mais semelhantes (top_k = 2 por padrão). Temas repetidos contam como um só.

## 5. Geração do Resultado Final
- O script principal (`main.py`) monta uma lista final contendo:
  - Título do vídeo
  - Tema classificado
  - Temas semelhantes (agrupados por similaridade)
- Os resultados são salvos em `data/output.json` em formato JSON, com indentação para facilitar leitura.

## 6. Saída e Consulta
- O usuário é informado que o processo foi finalizado e que os resultados estão disponíveis em `data/output.json`.
- O arquivo pode ser aberto para análise dos temas e agrupamentos.

## Diagrama do Fluxo

```mermaid
graph TD;
    A[Usuário informa URL do canal] --> B[Coleta de títulos com yt-dlp]
    B --> C[Classificação dos temas com Ollama]
    C --> D[Agrupamento semântico com Sentence Transformers + FAISS]
    D --> E[Geração do arquivo data/output.json]
    E --> F[Consulta dos resultados]
```

## Detalhes Técnicos

- **yt-dlp**: Ferramenta para extração de metadados de vídeos do YouTube.
- **Ollama + Mistral**: IA local para classificação de temas, na própria máquina.
- **Sentence Transformers**: Geração de embeddings para análise semântica.
- **FAISS**: Indexação e busca eficiente de similaridade entre temas.

## Personalização
- O número de títulos coletados pode ser alterado no parâmetro `limite` de `coletar_youtube_titulos`.
- O modelo do Ollama pode ser trocado no parâmetro `modelo` de `classificar_com_ollama`.
- O número de temas semelhantes pode ser ajustado no parâmetro `top_k` de `agrupar_por_tema`.

## Possíveis Expansões
- Suporte a outros tipos de classificação (ex: sentimento, categoria).
- Integração com outras fontes de dados (ex: TikTok, Instagram).
- Interface gráfica para facilitar o uso.

## Erros Comuns
- **Ollama não instalado ou não rodando**: O programa avisa e encerra.
- **Modelos não disponíveis**: Certifique-se de baixar o modelo desejado com `ollama pull <modelo>`.
- **Problemas de dependências**: Instale todos os pacotes do `requirements.txt`.
