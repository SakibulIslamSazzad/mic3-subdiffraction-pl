import json
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

# --- settings ---
MODEL = "tts/kokoro-v1.0.onnx"
VOICES = "tts/voices-v1.0.bin"
OUT = "video/"
VOICE = "am_michael"
SPEED = 1.22
LEAD_S = 0.5        # silence before speech in each scene
TAIL_S = 0.7        # silence after speech before the cut
MIN_S = [8, 10, 10, 10, 16, 12, 12, 10, 9]   # original scene lengths
# text written for speech: acronyms spelled, units in words
LINES = [
    "Hi, I'm Sakibul Islam Sazzad. For challenge one point five, I predict the "
    "photoluminescence of a halide perovskite film below the diffraction limit, "
    "using correlated A F M, with error bars.",
    "The same region was measured with A F M, time-resolved E F M, Kelvin probe, and "
    "photoluminescence. A F M resolves single wrinkles; the P L is blurred by optics "
    "and carrier diffusion into half-micron pixels.",
    "First, I register the raw P L onto the A F M frame by matching it against blurred "
    "topography: a flip, a two hundred seventy five degree rotation, and unit scale. "
    "Each P L pixel becomes a known footprint, with a P S F width of point six microns.",
    "That footprint is a forward operator. True P L is modelled as A F M features plus "
    "a smooth residual, and it must reproduce the measured P L once blurred. With "
    "Gaussian priors, the mean and the per-pixel uncertainty are exact.",
    "Deconvolution alone gives a smooth map. The A F M guided reconstruction resolves "
    "bright bands, about one micron wide, on individual wrinkle ridges. The line profile "
    "passes through the measured pixels, with a narrow uncertainty band.",
    "On held-out blocks, predicted through the forward operator, R squared is point "
    "seven one, versus point four one without A F M. And the error bars are calibrated: "
    "seventy two and ninety seven percent coverage at one and two sigma.",
    "P L is brighter on wrinkle ridges, where the E F M photo-charging dip is deeper. "
    "But P L lifetimes, eleven to fourteen nanoseconds, and the slow ion-like recovery, "
    "about three hundred microseconds, are both uniform. So ridges generate or emit more "
    "light; they do not recombine more slowly.",
    "With synthetic ground truth, sub-diffraction detail is recovered with a correlation "
    "of point nine eight. Texture that no A F M channel sees is lost, so I report the "
    "uncertainty as model-conditional.",
    "In short: a physics-first pipeline explains seventy one percent of held-out P L "
    "from A F M, with honest uncertainty, in two minutes on a laptop. The code is on "
    "GitHub. Thanks!",
]

# --- synthesize each scene, pad, record the scene length ---
kok = Kokoro(MODEL, VOICES)
plan = []
for i, text in enumerate(LINES):
    audio, sr = kok.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    speech_s = len(audio) / sr
    scene_s = max(MIN_S[i], round(LEAD_S + speech_s + TAIL_S, 2))
    pad_head = np.zeros(int(LEAD_S * sr), np.float32)
    pad_tail = np.zeros(int(scene_s * sr) - len(audio) - len(pad_head), np.float32)
    clip = np.concatenate([pad_head, audio.astype(np.float32), pad_tail])
    sf.write(OUT + "voice%02d.wav" % i, clip, sr)
    plan.append({"scene": i, "speech_s": round(speech_s, 2), "scene_s": scene_s})
    print(plan[-1])
total = sum(p["scene_s"] for p in plan)
json.dump(plan, open(OUT + "voice_plan.json", "w"), indent=1)
print("total seconds:", round(total, 1))
