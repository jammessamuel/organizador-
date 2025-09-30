# 📂 Organizador Automático de Arquivos

Este projeto em **Python** organiza automaticamente os arquivos de uma pasta em subpastas de acordo com suas extensões, deixando tudo mais limpo e fácil de encontrar.

---

## 🚀 Tecnologias
- Python 3
- [tkinter](https://docs.python.org/3/library/tkinter.html) (interface para seleção de pasta)
- [os](https://docs.python.org/3/library/os.html) (biblioteca padrão para manipulação de arquivos e diretórios)

---

## 📦 Instalação

Clone o repositório e crie um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

## ▶️ Como usar

1. Rode o script:
   ```bash
   python main.py

	2.	Selecione a pasta que deseja organizar (uma janela interativa vai abrir).

    3. Os arquivos serão automaticamente organizados em subpastas:

    📂 sua_pasta/
├── imagens/
│   ├── foto.png
│   └── desenho.jpg
├── documentos/
│   ├── contrato.pdf
│   └── relatorio.docx
├── musicas/
│   └── musica.mp3
├── videos/
│   └── video.mp4
├── compactados/
│   └── arquivos.zip
└── outros/