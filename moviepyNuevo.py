from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip

from moviepy.config import change_settings
change_settings({
    "IMAGEMAGICK_BINARY": r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"
}) # Opcional dependiendo de si es necesario por diferencias en configuración de moviepy, imagemagick y dependencias.

video_entrada = "video.mp4"

def lab_moviepy():

    try:
        video_entrada = "video.mp4"
        
        print(f"Cargando viendo {video_entrada}.")
        base = VideoFileClip(video_entrada)
        print("Video cargado.")
        
        print()
        
        print("Mostrando dimensiones y FPS del video.")
        ancho = base.w
        alto = base.h
        fps = base.fps
        print("Dimensiones:")
        print(f"Ancho: {ancho}")
        print(f"Alto: {alto}")
        print(f"FPS: {fps}")
        
        print()
        
        print("Ahora se extraerá un clip de 5 segundos del video. El clip empezará en el segundo 3 y concluirá en el segundo 8.")
        clip = base.subclip(3, 8)
        print("Clip extraído.")
        
        print()
        
        print("Ahora se aplicará un subtitulo al video.")        
        subtitulo = TextClip("Subtitulo prueba.",
                             fontsize=30,
                             color='white',
                             font='Arial',
                             stroke_color='black',
                             stroke_width=2)
        
        subtitulo_posicionado = subtitulo.set_position('center', 'bottom') \
                                         .set_duration(clip.duration)
        clip_final = CompositeVideoClip([clip, subtitulo_posicionado])                          
        print("Subtitulo aplicado")
        
        print()
        
        print("Ahora se renderizará el resultado y se exportará.")
        nombre = "resultado_video.mp4"
        clip_final.write_videofile(nombre, codec='libx264', fps=24)
        print(f"Video exporatdo. Nombre: {nombre}")
        

    except Exception as e:
        print(f"Error en el procesamiento de video: {e}")

if __name__ == "__main__":
    lab_moviepy()