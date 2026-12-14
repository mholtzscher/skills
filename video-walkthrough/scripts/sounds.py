"""Synthesize a warm lounge bed and three mouse clicks using only NumPy."""

import argparse
import hashlib
import math
import wave
from pathlib import Path

import numpy as np

RATE = 24_000

# One bar per tuple: bass note followed by an electric-piano voicing (MIDI).
PROGRESSIONS = (
    # Fmaj9 – Em7 – Am9 – C13 – Fmaj9 – Am7 – Dm9 – G13
    (
        (41, 57, 60, 64, 67),
        (40, 55, 59, 62, 64),
        (45, 55, 59, 60, 64),
        (36, 58, 62, 64, 69),
        (41, 57, 60, 64, 67),
        (45, 55, 60, 64, 69),
        (38, 53, 57, 60, 64),
        (43, 53, 59, 62, 64),
    ),
    # Ebmaj9 – Gm7 – Abmaj9 – Bb13 – Cm9 – Gm7 – Fm9 – Bb9
    (
        (39, 55, 58, 62, 65),
        (43, 53, 58, 62, 67),
        (44, 55, 58, 60, 63),
        (46, 56, 60, 62, 67),
        (36, 55, 58, 62, 63),
        (43, 53, 58, 62, 65),
        (41, 55, 56, 60, 63),
        (46, 56, 60, 62, 65),
    ),
)


def music(rng, frames):
    chords = PROGRESSIONS[rng.integers(len(PROGRESSIONS))]
    transpose = rng.integers(-2, 3)
    beat = round(RATE * 60 / rng.integers(78, 89))
    length = len(chords) * 4 * beat
    # Fold the last bar's tails over the downbeat for seamless repetition.
    mix = np.zeros(length + 4 * beat)

    def add(start, samples):
        i = round(start * beat)
        mix[i : i + len(samples)] += samples

    def note(start, midi, beats, level, bass=False):
        t = np.arange(round(beats * beat)) / RATE
        phase = 2 * np.pi * 440 * 2 ** ((midi + transpose - 69) / 12) * t
        if bass:
            tone = np.sin(phase) + 0.24 * np.sin(2 * phase)
        else:
            # Let the bright tine decay faster than the fundamental.
            tone = np.sin(phase + 0.32 * np.exp(-4 * t) * np.sin(2 * phase))
            tone += 0.12 * np.sin(2.003 * phase)
        envelope = (1 - np.exp(-95 * t)) * np.exp(-(1.6 if bass else 0.9) * t)
        envelope *= 1 - np.exp(-18 * (t[-1] - t))
        add(start, level * tone * envelope)

    t = np.arange(round(0.32 * RATE)) / RATE
    kick = np.sin(2 * np.pi * (56 * t - 0.9 * np.exp(-45 * t)))
    kick *= 0.45 * (1 - np.exp(-160 * t)) * np.exp(-18 * t)
    for bar, (root, *keys) in enumerate(chords):
        down = bar * 4
        note(down, root, 2.1, 1.1, bass=True)
        lift = rng.choice([2, 2.5, 2.75])
        note(down + lift, root + rng.choice([0, 7, 12]), 0.95, 0.67, bass=True)
        for j, key in enumerate(keys):
            note(down + 0.018 * j, key, 3.95, rng.uniform(0.44, 0.6))
        answer = rng.choice([1.5, 2.5, 3.5])
        for key in rng.choice(keys, 2, replace=False):
            note(down + answer, key, 1.2, 0.32)

        for pulse in (down, down + 2):
            add(pulse, kick)
            brush = np.convolve(rng.standard_normal(len(t)), np.ones(6) / 6, "same")
            add(pulse + 1.53, 0.09 * brush * (1 - np.exp(-90 * t)) * np.exp(-21 * t))

    loop = mix[:length]
    loop[: 4 * beat] += mix[length:]
    repeats, tail = divmod(frames, length)
    energy = repeats * np.sum(loop**2) + np.sum(loop[:tail] ** 2)
    rms = np.sqrt(energy / frames)
    return 0.7 * np.tanh(loop * (0.165 / max(rms, 1e-6)))


def click(rng):
    # Two damped impacts: switch travel and a lighter spring return.
    samples = np.zeros(round(0.12 * RATE))
    t = np.arange(round(0.032 * RATE)) / RATE
    for delay, level in ((0, 1), (rng.uniform(0.052, 0.082), 0.62)):
        noise = np.convolve(rng.standard_normal(len(t)), [0.25, 0.5, 0.25], "same")
        body = np.sin(2 * np.pi * rng.uniform(650, 920) * t)
        snap = np.sin(2 * np.pi * rng.uniform(1800, 2600) * t)
        impact = (body + 0.5 * snap) * np.exp(-490 * t) + noise * np.exp(-310 * t)
        i = round(delay * RATE)
        samples[i : i + len(t)] += level * impact * (1 - np.exp(-4300 * t))
    return samples * (0.5 / np.max(np.abs(samples)))


def write(path, samples, frames=None):
    pcm = np.rint(samples * 32767).astype("<i2").tobytes()
    repeats, tail = divmod(len(samples) if frames is None else frames, len(samples))
    with path.open("xb") as output, wave.open(output, "wb") as wav:
        wav.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        for _ in range(repeats):
            wav.writeframesraw(pcm)
        wav.writeframesraw(pcm[: 2 * tail])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("seconds", type=float)
    args = parser.parse_args()
    duration = args.seconds * RATE
    if not math.isfinite(duration) or round(duration) < 1:
        parser.error("seconds must give at least one sample")
    frames = round(duration)
    directory = args.output_dir.resolve()
    music_path = directory / "walkthrough-music.wav"
    click_paths = [directory / f"walkthrough-click-{i}.wav" for i in range(1, 4)]
    for path in [music_path, *click_paths]:
        if path.exists() or path.is_symlink():
            parser.error(f"output already exists: {path}. Move it before regenerating.")
    directory.mkdir(parents=True, exist_ok=True)
    seed = hashlib.sha256(bytes(directory)).digest()
    rng = np.random.default_rng(int.from_bytes(seed))
    write(music_path, music(rng, frames), frames)
    for path in click_paths:
        write(path, click(rng))


if __name__ == "__main__":
    main()
