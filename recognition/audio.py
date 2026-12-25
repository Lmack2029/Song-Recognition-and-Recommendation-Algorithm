import os
import sounddevice as sd
import numpy as np



def get_audio_from_mic(self):
    duration = 5.5  # seconds
    # frequency = 300  # Hz
    # Generate an audio signal
    # t = np.linspace(0, duration, int(duration * 44100), False)
    # audio = np.sin(2 * np.pi * frequency * t)
    # Play the audio
    myrecording = sd.rec(int(duration*44100), samplerate=4410, channels=1)
    sd.wait()

    
def play_audio(self):

    value = get_audio_from_mic()

    play = sd.play(value, samplerate=44100*5.5)
    sd.wait()  # Wait for the audio to finish playing

    sd.get_stream(play)

play_audio
