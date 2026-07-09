import pyaudio
import numpy as np
import noisereduce as nr

def start_audio():
    p = pyaudio.PyAudio()

    stream = p.open(format=pyaudio.paInt16,
                    channels=1,
                    rate=44100,
                    input=True,
                    frames_per_buffer=1024)

    print("Listening...")

    while True:
        data = np.frombuffer(stream.read(1024), dtype=np.int16)

        # Reduce noise
        reduced_noise = nr.reduce_noise(y=data, sr=44100)