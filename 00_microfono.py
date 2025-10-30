import gradio as gr
from pydub import AudioSegment
import os


def save_audio(audio):
    if audio is None:
        return "No se grabó ningún audio"

    # Manejar si audio es una cadena o una tupla
    if isinstance(audio, str):
        audio_path = audio
    else:
        # audio es una tupla: (path, sample_rate, ...)
        audio_path, sr = audio[:2]  # Tomar solo los primeros dos valores

    if not os.path.isfile(audio_path):
        return f"Archivo de audio no válido o no encontrado: {audio_path}"

    # Cargar el audio desde WAV
    sound = AudioSegment.from_wav(audio_path)

    # Definir el path de salida
    output_path = "audio_grabado.mp3"

    # Exportar como MP3
    sound.export(output_path, format="mp3")

    return f"Audio guardado como {output_path}"


# Crear la interfaz de Gradio
with gr.Blocks() as demo:
    gr.Markdown("# Grabadora de Audio")
    gr.Markdown(
        "Haz clic en el botón de grabar para abrir el micrófono y grabar audio. Luego, guarda como MP3."
    )

    audio_input = gr.Audio(
        sources=["microphone"], type="filepath", label="Grabar Audio"
    )

    save_button = gr.Button("Guardar Audio como MP3")

    output = gr.Textbox(label="Resultado")

    save_button.click(save_audio, inputs=audio_input, outputs=output)

# Lanzar la app
if __name__ == "__main__":
    demo.launch(pwa=False)
