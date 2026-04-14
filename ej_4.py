import numpy as np
from PIL import Image
import cv2 # Import the main OpenCV library
from google.colab.patches import cv2_imshow # Import the display function for Colab

def R1(x1, x2, y1, x, img):
    fQ11 = img[y1, x1]
    fQ21 = img[y1, x2]

    if x2 == x1:
        return fQ11
    return ((x2 - x)/(x2 - x1)) * fQ11 + ((x - x1)/(x2 - x1)) * fQ21

def R2(x1, x2, y2, x, img):
    fQ12 = img[y2, x1]
    fQ22 = img[y2, x2]

    if x2 == x1:
        return fQ12
    return ((x2 - x)/(x2 - x1)) * fQ12 + ((x - x1)/(x2 - x1)) * fQ22

def f_P(x1, x2, y1, y2, x, y, img):
    fR1 = R1(x1, x2, y1, x, img)
    fR2 = R2(x1, x2, y2, x, img)

    if y2 == y1:
        return fR1
    return ((y2 - y)/(y2 - y1)) * fR1 + ((y - y1)/(y2 - y1)) * fR2

def main():
    img_recrear = np.zeros((64, 64))
    ruta = "/content/sample_data/imagen_drone_8_8.png"
    # Usamos ../ para retroceder niveles de carpeta
    img_original = np.array(Image.open(ruta).convert('L'))

    for fila in range(len(img_recrear)):
        for columna in range(len(img_recrear)):

            # Veo qué pixel representa
            x1 = int(columna * 1/8) # un 1/8 representa la escala es decir 8/64
            y1 = int(fila * 1/8)

            x2 = x1 + 1
            y2 = y1 + 1
            if x2 == 8: x2 = 7
            if y2 == 8: y2 = 7

            # Interpolación bilineal
            px_proyectado = f_P(x1, x2, y1, y2, columna * 1/8, fila * 1/8, img_original)
            img_recrear[fila][columna] = px_proyectado

    # matriz a imagen
    imagen_final_original = Image.fromarray(img_original.astype('uint8'))
    imagen_final_recreada = Image.fromarray(img_recrear.astype('uint8'))

    imagen_final_original.show
    print('\n')
    display(imagen_final_recreada)

    print('\n', '--------------------------------', '\n', 'imagen recreada con la libreria cv2:', '\n')

    img = cv2.imread(ruta, cv2.IMREAD_GRAYSCALE) # Use cv2 for imread
    output_cv2 = cv2.resize(img, (64, 64), interpolation=cv2.INTER_LINEAR) # Use cv2 for resize
    cv2_imshow(output_cv2) # Use cv2_imshow for display in Colab

main()