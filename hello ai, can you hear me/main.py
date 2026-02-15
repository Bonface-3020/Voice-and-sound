import pyaudio
import wave

# Settings
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK = 1024
RECORD_SECONDS = 5
OUTPUT_FILENAME = "recording.wav"

def record_and_save():
    p = pyaudio.PyAudio()
    
    # Open Stream
    stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE,
                    input=True, frames_per_buffer=CHUNK)

    print(f"* Recording for {RECORD_SECONDS} seconds...")
    frames = []

    for _ in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)
        frames.append(data)

    print("* Done recording.")

    # Stop and Close
    stream.stop_stream()
    stream.close()
    p.terminate()

    # Save to WAV
    with wave.open(OUTPUT_FILENAME, 'wb') as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(b''.join(frames))
    
    print(f"File saved as: {OUTPUT_FILENAME}")

if __name__ == "__main__":
    record_and_save()