import sys


def txt_importer(path_file):
    if not path_file.endswith(".txt"):
        print("Formato inválido",
              file=sys.stderr)
        return []

    try:
        with open(path_file, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file.readlines()]
            return lines
    except FileNotFoundError:
        print(f"Arquivo {path_file} não encontrado", file=sys.stderr)
        return []
    except Exception as e:
        print(f"Erro ao ler o arquivo {path_file}: {e}", file=sys.stderr)
        return []


path = "caminho/do/arquivo.txt"
lines = txt_importer(path)

if lines:
    print("Linhas do arquivo:")
    for line in lines:
        print(line)
else:
    print("Não foi possível importar as linhas do arquivo.")
