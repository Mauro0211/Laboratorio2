import sys
from pathlib import Path
from PIL import Image, ImageFilter,ImageDraw, ImageFont

# --- 1. CONFIGURACIÓN DEL ENTORNO PORTABLE Y DIRECCIONES ---

script_dir = Path(__file__).resolve().parent
suite_root = script_dir.parent
lib_folder = suite_root / "Lib" / "site-packages"
if str(lib_folder) not in sys.path:
    sys.path.insert(0, str(lib_folder))


def lab_pillow():
    ruta_imagen = "image2.jpg"
    salida = "imagen_objetivo.png"

    try:
        # PASO 1: Leer el archivo y cargar su contenido en memoria
        with Image.open(ruta_imagen) as img:
            
            formato = img.format
            dimensiones = img.size
            color_mode = img.mode
            img.load()
            print("--- METADATOS DE LA IMAGEN ---")
            print(f"Formato: {formato}")
            print(f"Tamaño: {dimensiones[0]}px de ancho x {dimensiones[1]}px de alto")
            print(f"Modo de color: {color_mode}")
            
            limite_maximo = (800, 800)
            img.thumbnail(limite_maximo, Image.Resampling.LANCZOS)

            print("\n---TRANFORMACION DE IMAGEN---")
            print(f"Nueva resolucion: {img.width}x{img.height} px")

          
            
            


             # PASO 2: Aplicar un filtro de desenfoque a la imagen
          
            imagen_final = img.filter(ImageFilter.GaussianBlur(radius=5))
            imagen_procesada = img.filter(ImageFilter.GaussianBlur(radius=5))
            imagen_final = imagen_procesada.convert("RGB")
            dibujo = ImageDraw.Draw(imagen_final)
            
            texto = "Propiedad Suite Multimedia"
            fuente = ImageFont.load_default()
            ancho, alto = imagen_final.size
            posicion = (ancho - 200, alto - 25)
            dibujo.text(posicion, texto, font=fuente, fill=(255, 255, 255))
            
            
            img.save(salida)
        # PASO 3: Guardar el resultado
           
            imagen_final.save(salida,"PNG", optimize=True, quality=95)
            
        print(f"Imagen guardada en {salida}")

    except Exception as e:
        print(f"Ocurrió un error: {e}")

if __name__ == "__main__":
    lab_pillow()