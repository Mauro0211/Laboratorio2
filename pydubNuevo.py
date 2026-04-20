from pydub import AudioSegment
from pathlib import Path

script_dir = Path(__file__).resolve().parent
suite_root = script_dir.parent

def lab_pydub():

    try:
        audio_entrada1 = "himnoapure.mp3"
        
        print(f"Abriendo archivo: {audio_entrada1}")
        
        audio_cargado1 = AudioSegment.from_file(audio_entrada1, format="mp3")
        
        print("Audio cargado")
        
        print(f"Duración en segundos de {audio_entrada1}: {audio_cargado1.duration_seconds}")
        print(f"Numero de canales de {audio_entrada1}: {audio_cargado1.channels}")
        
        print("Se va a extraer un segmenteo de los primeros 10 segundos del audio.")
        
        inicio_segmento = 0
        fin_segmento = 10000
        
        segmento = audio_cargado1[inicio_segmento:fin_segmento]
        
        print("Segmento extraído.")
        
        print()
        
        print("Se aumentarán 10 dB del audio")
        segmento += 10
        print("dB aumentados")
        
        print()
        
        print("Ahora se aplicará un fade-in y un fade-out de 1500ms al audio")
        duracion_fade = 1500
        segmento = segmento.fade_in(duracion_fade)
        segmento = segmento.fade_out(duracion_fade)
        print("Fade-in y fade-out aplicado")
        
        print()
        
        print("Ahora se va a unir el audio que hemos modificado con otro audio llamado 'audio_objetivo.mp3'")
        audio2 = AudioSegment.from_file("audio_objetivo.mp3", format="mp3")
        resultado = segmento + audio2
        print("Audios unidos.")
        
        print()
        
        print("Ahora se exportará el resultado")
        nombre = "resultado_audio.mp3"
        resultado.export(nombre, format="mp3")
        print(f"Audio exportado. Nombre: {nombre}")

    except Exception as e:
        print(f"Error en el procesamiento de audio: {e}")

if __name__ == "__main__":
    lab_pydub()