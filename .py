#Importing libraries and modules
import pyaudio
import wave 
import tkinter as tk 

#settings for audio stream so program knows what to expect/write
CHUNK = 1024 
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100 
OUTPUT_FILENAME = "output.wav"

#connects python program to computers audio system
audio = pyaudio.PyAudio()

recording = False

global frames
frames = []

# define start recording and stop recording functions 
def start_recording():
    status_label.config(text="Recording...")
    global recording
    recording = True

    #Start recording 
    global stream
    stream = audio.open(format = FORMAT, channels = CHANNELS, rate = RATE, input=True, frames_per_buffer=CHUNK)
    print("Recording...")
    
   
    
    frames.clear()
    record_loop()
   

def stop_recording():
    status_label.config(text="Recording finished.")
    #stop recording
    global recording
    recording = False

    stream.stop_stream()
    stream.close()
    
    #Save the recording
    wf = wave.open(OUTPUT_FILENAME, 'wb') # opens a file in write-binary code
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(audio.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames)) # joins audio data into a single byte string 
    wf.close()


def record_loop():
    if recording:
        try:
            data = stream.read(CHUNK)
            frames.append(data)
        except OSError as e:
            print("Audio read error:", e)
            status_label.config(text = "Error during recording")
            stop_recording()
            
        root.after(10, record_loop) # call again after 10 seconds

# create root window 
root = tk.Tk()
root.title("Audio recorder")

# create record and stop recording buttons 
record_button = tk.Button(root, text = "record", command = start_recording)

stop_button = tk.Button(root, text = "stop recording", command = stop_recording)
# status label
status_label = tk.Label(root, text = "ready to record")

#place buttons and label
record_button.pack(pady=10)
stop_button.pack(pady=10)
status_label.pack(pady=20)

root.mainloop()
