import pyaudio
import wave 

CHUNK = 1024 
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100 
RECORD_SECONDS = 5 
OUTPUT_FILENAME = "output.wav"

audio = pyaudio.PyAudio()

#Start recording 
stream = audio.open(format = FORMAT, channels = CHANNELS, rate = RATE, input=True, frames_per_buffer=CHUNK)
print("Recording...")

frames = []

for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
    data = stream.read(CHUNK)
    frames.append(data)

print("Finished recording.")

#stop recording
stream.stop_stream()
stream.close()
audio.terminate()

#Save the recording
wf = wave.open(OUTPUT_FILENAME, 'wb') # opens a file in write-binary code
wf.setnchannels(CHANNELS)
wf.setsampwidth(audio.get_sample_size(FORMAT))
wf.setframerate(RATE)
wf.writeframes(b''.join(frames)) # joins audio data into a single byte string 
wf.close()
