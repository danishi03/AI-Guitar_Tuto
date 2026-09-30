import numpy as np
import librosa


def detect_pitch(audio, sample_rate):
    """
    Detect the fundamental frequency of an audio signal.
    """

    # Guitar fundamentals span roughly 82 Hz (low E) to 1.3 kHz (high frets).
    # A longer frame helps pYIN resolve low notes; the lower confidence cutoff
    # accommodates short, decaying plucks captured by a built-in microphone.
    pitches, voiced_flag, voiced_prob = librosa.pyin(
        audio,
        fmin=70,
        fmax=1300,
        sr=sample_rate,
        frame_length=4096,
        hop_length=512,
    )

    # Keep voiced frames with moderate confidence. Require multiple frames so
    # an isolated transient is not reported as a note.
    valid_pitches = pitches[
        (~np.isnan(pitches)) &
        (voiced_prob >= 0.15)
    ]

    if len(valid_pitches) < 3:
        return None

    # Use the median to reduce occasional wrong detections
    frequency = np.median(valid_pitches)

    return frequency



def frequency_to_note(frequency):
    """
    Convert a frequency in Hz to the nearest musical note.

    Parameters:
        frequency: Frequency in Hz

    Returns:
        str: Musical note name
    """

    if frequency is None or frequency <= 0:
        return None

    # Standard guitar note reference
    A4 = 440.0

    # Calculate how many semitones away from A4
    semitones = round(12 * np.log2(frequency / A4))

    # Note names
    note_names = [
        "C", "C#", "D", "D#", "E", "F",
        "F#", "G", "G#", "A", "A#", "B"
    ]

    # Calculate note and octave
    note_index = (semitones + 9) % 12
    octave = 4 + (semitones + 9) // 12

    return f"{note_names[note_index]}{octave}"
