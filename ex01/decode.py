import sys
import os
import base64

def decode_image(base64_str: str) -> bytes:
    return base64.b64decode(base64_str)

def main():
    # Verifica se o argumento foi passado
    if len(sys.argv) != 2:
        print("Uso: python3 decode.py caminho/para/arquivo.txt")
        sys.exit(1)

    # Caminho do arquivo de entrada
    input_path = sys.argv[1]

    # Verifica se o arquivo existe
    if not os.path.exists(input_path):
        print(f"Erro: arquivo '{input_path}' não encontrado.")
        sys.exit(1)

    # Lê o conteúdo do arquivo .txt
    with open(input_path, "r") as f:
        base64_data = f.read().strip()

    # Remove prefixo, se existir
    prefix = "data:image/jpeg;base64,"
    if base64_data.startswith(prefix):
        base64_data = base64_data[len(prefix):]

    # Decodifica a string base64
    image_bytes = decode_image(base64_data)

    # Gera o caminho de saída (.jpg)
    output_path = os.path.splitext(input_path)[0] + ".jpg"

    # Salva os bytes como imagem
    with open(output_path, "wb") as img_file:
        img_file.write(image_bytes)

    # Mensagem final
    print(f"{output_path} saved!")

if __name__ == "__main__":
    main()
