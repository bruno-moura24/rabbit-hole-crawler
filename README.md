# Rabbit Hole Crawler

![IA Local](https://img.shields.io/badge/IA-Local-informational)
![Status](https://img.shields.io/badge/Projeto-Estudo-blue)
[![Testes](https://github.com/bruno-moura24/rabbit-hole-crawler/actions/workflows/testes.yml/badge.svg)](https://github.com/bruno-moura24/rabbit-hole-crawler/actions/workflows/testes.yml)

## Visão Geral

Rabbit Hole Crawler é uma ferramenta automatizada para coleta, classificação e agrupamento de títulos de vídeos de canais do YouTube. Utiliza IA local para identificar temas principais e agrupa os conteúdos por similaridade semântica, facilitando a análise de tendências e interesses de canais.

## Funcionalidades

- **Coleta de Títulos**: Extrai os títulos dos vídeos de um canal do YouTube informado pelo usuário (os 10 primeiros, por padrão).
- **Classificação de Temas**: Utiliza um modelo local (Ollama + Mistral) para classificar cada título em um tema principal.
- **Agrupamento Semântico**: Para cada tema, aponta até dois outros temas parecidos, usando embeddings multilíngues e FAISS.
- **Exportação de Resultados**: Salva os dados processados em `data/output.json` para fácil consulta e análise.
- **Falhas explicadas**: Se o canal não abrir ou o modelo falhar, o programa diz o motivo e mantém o resultado anterior.

## Estrutura do Projeto

```
├── data/
│   └── output.json           # Resultados finais
├── docs/
│   └── fluxo.md              # Documentação detalhada do fluxo
├── src/
│   ├── main.py               # Script principal
│   ├── crawler.py            # Coleta de títulos do YouTube
│   ├── classifier_local.py   # Classificação de temas com IA local
│   └── embedder.py           # Agrupamento semântico
├── tests/                    # Testes automatizados
├── requirements.txt          # Dependências do projeto
└── README.md                 # Este arquivo
```

## Instalação

1. **Clone o repositório:**
   ```powershell
   git clone https://github.com/bruno-moura24/rabbit-hole-crawler.git
   cd rabbit-hole-crawler
   ```

2. **Crie e ative um ambiente virtual (opcional, recomendado):**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Instale as dependências:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Instale o Ollama:**
   - Siga as instruções em https://ollama.com/download para instalar o Ollama.
   - Certifique-se de que o modelo `mistral` está disponível localmente:
     ```powershell
     ollama pull mistral
     ```

## Como Utilizar

1. **Execute o script principal:**
   ```powershell
   python src/main.py
   ```

2. **Informe a URL do canal do YouTube** quando solicitado, por exemplo `https://www.youtube.com/@NASA`.

3. O programa irá:
   - Coletar os títulos dos vídeos do canal.
   - Classificar cada título em um tema principal usando IA local.
   - Agrupar os temas por similaridade semântica. Na primeira vez, ele baixa o modelo de similaridade (cerca de 460 MB).
   - Salvar os resultados em `data/output.json`.

4. **Consulte os resultados:**
   - Abra o arquivo `data/output.json` para visualizar os títulos, temas e agrupamentos.

## Exemplo de Saída

```json
[
  {
    "titulo": "ELE SÓ IA VISITAR O PAI NA FAZENDA, MAS ACABOU SENDO ABDUZIDO POR ALIENÍGENAS!",
    "tema": "Ficção Científica ou Fantasia",
    "temas_semelhantes": ["Televisão (TV) ou Cinema", "Aventura marinha ou Animais Marinhos"]
  },
  ...
]
```

## Testes

```powershell
pip install -r requirements-dev.txt
python -m pytest
```

Os testes não precisam de internet nem do Ollama: usam um servidor local que responde como ele. Eles rodam no GitHub a cada envio.

## Requisitos

- Python 3.11+
- Ollama instalado e configurado
- Modelo `mistral` baixado no Ollama

## Observações

- O agrupamento semântico depende da qualidade dos embeddings e do modelo utilizado.
- O Ollama deve estar rodando para a classificação funcionar. Se ele estiver em outro endereço, informe na variável `OLLAMA_URL`.
- A classificação roda na sua máquina. A internet é usada para ler o canal no YouTube e para baixar o modelo de similaridade.
- O projeto pode ser expandido para outros tipos de classificação ou fontes de dados.

## 📘 Documentação complementar

Veja o [fluxo detalhado do projeto](docs/fluxo.md) para entender passo a passo como a IA local processa os dados.

## 🧾 Nota

Este projeto foi desenvolvido exclusivamente para fins educacionais e de demonstração de habilidades em inteligência artificial local, NLP e agrupamento semântico.  
Não possui vínculo com nenhuma instituição, canal, ou plataforma externa, nem deve ser utilizado para coleta de dados em larga escala sem consentimento.

Use com responsabilidade. ✅

## 📄 Licença

[MIT](LICENSE)
