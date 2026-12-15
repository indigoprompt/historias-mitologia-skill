"""Voz gratis en local con Qwen3-TTS (VoiceDesign).
Funciona en Windows y en Mac. Va rápida con tarjeta NVIDIA de 8 GB o más, o en Mac con chip Apple (M1 o superior);
sin ninguna de las dos usa el procesador (funciona, pero tarda bastante más).
Instalar (Python 3.11, en un entorno aparte):
  Windows con NVIDIA:  pip install torch --index-url https://download.pytorch.org/whl/cu128
  Mac o sin NVIDIA:    pip install torch
  En los dos casos:    pip install qwen-tts soundfile
Uso:
  python voz_qwen.py salida.wav "Texto que se lee." ["Cómo es la voz"]
La primera vez descarga el modelo (unos minutos)."""
import os, sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

if len(sys.argv) < 3:
    raise SystemExit(__doc__)
salida, texto = sys.argv[1], sys.argv[2]
voz = sys.argv[3] if len(sys.argv) > 3 else "Voz masculina adulta de narrador, castellano de España, cálida y con energía, ritmo de cuento épico."
forzar = os.environ.get("VOZ_DISPOSITIVO", "")  # "cpu" para forzar el procesador
if forzar != "cpu" and torch.cuda.is_available():
    disp, tipo = "cuda:0", torch.bfloat16
elif forzar != "cpu" and getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
    disp, tipo = "mps", torch.float32
else:
    disp, tipo = "cpu", torch.float32
    print("Sin NVIDIA ni chip Apple: uso el procesador (va lento, unos minutos por frase).", flush=True)
t0 = time.time()
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map=disp, dtype=tipo)
t1 = time.time()
wavs, sr = m.generate_voice_design(text=texto, language="Spanish", instruct=voz)
sf.write(salida, wavs[0], sr)
print("carga s:", round(t1 - t0, 1), "genera s:", round(time.time() - t1, 1), "dur s:", round(len(wavs[0]) / sr, 2),
      "dispositivo:", disp)
