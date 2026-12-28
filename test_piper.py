from app.piper import synthesize

wav = synthesize(
    "Tämä on ensimmäinen testi.",
    "fi_FI-harri-medium",
)

print(wav)
