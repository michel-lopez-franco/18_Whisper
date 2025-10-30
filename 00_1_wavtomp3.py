from pydub import AudioSegment

# Cargar un archivo de audio (por ejemplo, WAV)

audio = AudioSegment.from_wav("output.wav")

# Exportar a MP3
audio.export("audio.mp3", format="mp3")
