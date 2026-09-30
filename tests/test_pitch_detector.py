import numpy as np

from src.audio.pitch_detector import detect_pitch, frequency_to_note


# Standard guitar tuning
guitar_strings = {
    "6th string": ("E2", 82.41),
    "5th string": ("A2", 110.00),
    "4th string": ("D3", 146.83),
    "3rd string": ("G3", 196.00),
    "2nd string": ("B3", 246.94),
    "1st string": ("E4", 329.63),
}

sample_rate = 22050
duration = 2.0


for string, (expected_note, frequency) in guitar_strings.items():

    # Create simulated guitar note
    time = np.linspace(
        0,
        duration,
        int(sample_rate * duration),
        endpoint=False
    )

    audio = np.sin(2 * np.pi * frequency * time)

    # Detect pitch
    detected_frequency = detect_pitch(audio, sample_rate)

    # Convert frequency to note
    detected_note = frequency_to_note(detected_frequency)

    print()
    print(string)
    print("Expected:", expected_note, "-", frequency, "Hz")
    print("Detected:", detected_note, "-", detected_frequency, "Hz")