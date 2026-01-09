import os
import shutil

# Obtém o caminho do diretório onde o script está localizado
path = '.'

# Lista todos os arquivos e diretórios no caminho
try:
    files = os.listdir(path)
except FileNotFoundError:
    print(f"Erro: O diretório '{os.path.abspath(path)}' não foi encontrado.")
    exit()

# Obtém o nome do próprio script para não o mover
script_name = os.path.basename(__file__)

print(f"Organizando arquivos em: {os.path.abspath(path)}")

for file in files:
    # Constrói o caminho completo do arquivo
    full_file_path = os.path.join(path, file)

    # Verifica se é um arquivo e não o próprio script
    if os.path.isfile(full_file_path) and file != script_name:
        # Pega a extensão do arquivo (ex: .txt, .pdf)
        # We want the folder name without the dot.
        extension = os.path.splitext(file)[1].replace('.', '')

        # Se não houver extensão, podemos pular ou mover para uma pasta "sem_extensao"
        if not extension:
            extension = 'sem_extensao'

        # Cria o diretório de destino para a extensão, se não existir
        destination_dir = os.path.join(path, extension)
        if not os.path.exists(destination_dir):
            try:
                os.makedirs(destination_dir)
                print(f"Pasta '{destination_dir}' criada.")
            except OSError as e:
                print(f"Erro ao criar a pasta '{destination_dir}': {e}")
                continue

        # Move o arquivo para o diretório de destino
        try:
            shutil.move(full_file_path, os.path.join(destination_dir, file))
            print(f"Movido: '{file}' -> '{destination_dir}/'")
        except shutil.Error as e:
            print(f"Erro ao mover '{file}': {e}")

print("\nOrganização de arquivos concluída!")
