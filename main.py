import os
from tkinter.filedialog import askdirectory

caminho = askdirectory(title='Selecione uma pasta: ')

listas_arquivos = os.listdir(caminho)

locais = {
    'imagens': ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff'],
    'documentos': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
    'musicas': ['.mp3', '.wav', '.aac', '.flac'],
    'videos': ['.mp4', '.avi', '.mkv', '.mov'],
    'compactados': ['.zip', '.rar', '.7z', '.tar.gz'],
    'outros': []
}

for arquivo in listas_arquivos:
  nome, extensao = os.path.splitext(f'{caminho}/{arquivo}')
  for pasta in locais:
    if extensao in locais[pasta]:
      if not os.path.exists(f'{caminho}/{pasta}'):
        os.makedirs(f'{caminho}/{pasta}')
    os.rename(f'caminho/{arquivo}', f'caminho/nome_novo')
        