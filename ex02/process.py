import sys
import os
from PIL import Image

def process_image(image: Image.Image) -> Image.Image:
    """
    Redimensiona a imagem mantendo proporção (máx. 500x500)
    e converte para tons de cinza.
    """
    # Limite máximo de tamanho
    max_size = (500, 500)
    
    # Cria uma cópia da imagem original
    processed = image.copy()

    # Redimensiona mantendo proporção (in-place)
    processed.thumbnail(max_size)

    # Converte para tons de cinza
    processed = processed.convert("L")

    return processed

def main():
    if len(sys.argv) != 2:
        print("Uso: python3 process.py caminho/para/imagem.jpg")
        sys.exit(1)

    input_path = sys.argv[1]

    if not os.path.exists(input_path):
        print(f"Erro: arquivo '{input_path}' não encontrado.")
        sys.exit(1)

    # Abre a imagem original
    with Image.open(input_path) as img:
        processed_img = process_image(img)

        # Gera o novo nome com sufixo _processed.jpg
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_processed.jpg"

        # Salva a imagem processada
        processed_img.save(output_path)

        print(f"{output_path} saved!")

if __name__ == "__main__":
    main()
