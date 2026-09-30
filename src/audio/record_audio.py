import sounddevice as sd
import soundfile as sf


# Recording settings
sample_rate = 44100
duration = 5
output_file = "data/audio_test.wav"


print("Recording...")
print("Play a guitar note while recording.")

# Record from the default microphone
audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="float32",
    device=1
)

sd.wait()

# Save the recording
sf.write(output_file, audio, sample_rate)

print("Recording finished.")
print("Saved to:", output_file)