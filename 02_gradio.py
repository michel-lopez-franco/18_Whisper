import gradio as gr
import whisper

model = whisper.load_model("base")


def transcribe_audio(audio):
    result = model.transcribe(audio)
    return result["text"]


interface = gr.Interface(
    fn=transcribe_audio,
    inputs=gr.Audio(type="filepath"),
    outputs="text",
    title="Transcripción de Audio con Whisper",
    description="Sube un archivo de audio para obtener su transcripción.",
)

interface.launch()
