"""Voz gratis en local con Qwen3-TTS (VoiceDesign). Requisito: tarjeta NVIDIA con 8 GB o más (solo CUDA).
Instalar (Python 3.11, en un entorno aparte):
  pip install torch --index-url https://download.pytorch.org/whl/cu128
  pip install qwen-tts soundfile
Uso:
  python voz_qwen.py salida.wav "Texto que se lee." ["Cómo es la voz"]
La primera vez descarga el modelo (unos minutos)."""
import sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

if len(sys.argv) < 3:
    raise SystemExit(__doc__)
salida, texto = sys.argv[1], sys.argv[2]
voz = sys.argv[3] if len(sys.argv) > 3 else "Voz masculina adulta de narrador, castellano de España, cálida y con energía, ritmo de cuento épico."
if not torch.cuda.is_available():
    raise SystemExit("No hay tarjeta NVIDIA con CUDA: esta voz necesita una de 8 GB o más.")
t0 = time.time()
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cuda:0", dtype=torch.bfloat16)
t1 = time.time()
wavs, sr = m.generate_voice_design(text=texto, language="Spanish", instruct=voz)
sf.write(salida, wavs[0], sr)
print("carga s:", round(t1 - t0, 1), "genera s:", round(time.time() - t1, 1), "dur s:", round(len(wavs[0]) / sr, 2),
      "VRAM GB:", round(torch.cuda.max_memory_allocated() / 1e9, 2))
