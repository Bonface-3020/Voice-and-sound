import pyaudio
import numpy as np
import matplotlib.pyplot as plt

RATE = 16000
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1


def record_audio(label):
    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)

    print(f"\n{label}")
    print("Press Ctrl+C to stop recording")

    frames = []

    try:
        while True:
            frames.append(stream.read(CHUNK, exception_on_overflow=False))
    except KeyboardInterrupt:
        pass

    stream.stop_stream()
    stream.close()
    p.terminate()

    return b''.join(frames)


def analyze_audio(data):
    samples = np.frombuffer(data, dtype=np.int16)

    return {
        "samples": samples,
        "duration": len(samples) / RATE,
        "avg_amplitude": np.mean(np.abs(samples)),
        "max_amplitude": np.max(np.abs(samples))
    }


def compare(stats1, stats2):
    print("\n=== COMPARISON ===")

    duration_diff = ((stats2["duration"] - stats1["duration"]) / stats1["duration"]) * 100
    volume_diff = ((stats2["avg_amplitude"] - stats1["avg_amplitude"]) / stats1["avg_amplitude"]) * 100

    print(f"Duration change: {duration_diff:.1f}%")
    print(f"Average volume change: {volume_diff:.1f}%")


def plot_waveforms(stats1, stats2):
    t1 = np.linspace(0, stats1["duration"], len(stats1["samples"]))
    t2 = np.linspace(0, stats2["duration"], len(stats2["samples"]))

    plt.figure(figsize=(12, 6))

    plt.subplot(2, 1, 1)
    plt.plot(t1, stats1["samples"])
    plt.title("Recording 1")
    plt.ylabel("Amplitude")

    plt.subplot(2, 1, 2)
    plt.plot(t2, stats2["samples"])
    plt.title("Recording 2")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Amplitude")

    plt.tight_layout()
    plt.show()


def main():
    audio1 = record_audio("Recording 1: Speak normally")
    stats1 = analyze_audio(audio1)

    input("\nPress Enter to record again (change your voice)...")

    audio2 = record_audio("Recording 2: Speak differently")
    stats2 = analyze_audio(audio2)

    print("\nRecording 1")
    print(f"Duration: {stats1['duration']:.2f}s")
    print(f"Avg Amplitude: {stats1['avg_amplitude']:.0f}")
    print(f"Max Amplitude: {stats1['max_amplitude']:.0f}")

    print("\nRecording 2")
    print(f"Duration: {stats2['duration']:.2f}s")
    print(f"Avg Amplitude: {stats2['avg_amplitude']:.0f}")
    print(f"Max Amplitude: {stats2['max_amplitude']:.0f}")

    compare(stats1, stats2)
    plot_waveforms(stats1, stats2)


if __name__ == "__main__":
    main()
