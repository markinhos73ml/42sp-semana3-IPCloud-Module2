from PIL import Image
from process import process_image

def test_process_image():
    img = Image.new("RGB", (1000, 800), color="red")
    processed = process_image(img)

    assert processed.mode == "L"
    assert processed.size[0] <= 500 and processed.size[1] <= 500
    print("Teste passou")

test_process_image()
