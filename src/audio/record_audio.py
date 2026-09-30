import sounddevice as sd
import soundfile as sf
import numpy as np
from pathlib import Path


# Recording settings
duration = 5
probe_duration = 1
output_dir = Path(__file__).resolve().parents[2] / "data"
output_dir.mkdir(parents=True, exist_ok=True)
output_file = output_dir / "audio_test.wav"
channels = 1

input_devices = [
    (index, info)
    for index, info in enumerate(sd.query_devices())
    if info["max_input_channels"] > 0
]
if not input_devices:
    raise RuntimeError("No audio input devices are available.")

print("Checking available microphones. Play or strum one guitar note during each check.")
best_device = None
best_info = None
best_level = -1.0

for device_id, info in input_devices:
    sample_rate = int(info["default_samplerate"])
    try:
        probe = sd.rec(
            int(probe_duration * sample_rate),
            samplerate=sample_rate,
            channels=channels,
            dtype="float32",
            device=device_id,
        )
        sd.wait()
        level = float(np.sqrt(np.mean(np.square(probe))))
        print(f"Device {device_id}: {info['name']} — input level {level:.4f}")
        if level > best_level:
            best_device = device_id
            best_info = info
            best_level = level
    except sd.PortAudioError as exc:
        print(f"Device {device_id}: {info['name']} — unavailable ({exc})")

if best_device is None or best_level < 0.001:
    raise RuntimeError(
        "No microphone captured usable audio. Check macOS Microphone permission, "
        "then try again while playing a note."
    )

sample_rate = int(best_info["default_samplerate"])
print(f"\nSelected: {best_info['name']} (device {best_device})")
print(f"Recording for {duration} seconds. Play one clear guitar note now...")
audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=channels,
    dtype="float32",
    device=best_device,
)
sd.wait()

# Save the recording
sf.write(output_file, audio, sample_rate)

print("Recording finished.")
print("Saved to:", output_file)
