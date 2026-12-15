# Historias de mitología · Anima tu historia con Claude

Skill gratuita para Claude que convierte tu idea en una historia animada al estilo de la mitología griega: dibujo 2D con contorno marrón, personajes de palote y vídeo vertical u horizontal listo para redes.

Claude escribe el guion, propone los planos, prepara los encargos de dibujo, pone subtítulos, sonidos y música, y monta el vídeo en tu ordenador. Tú dibujas cada plano en Google Flow (gratis) y apruebas.

## Instalación

Pega esto en Claude Code:

```
Instala la skill de este enlace: https://github.com/indigoprompt/historias-mitologia-skill
```

Claude la descarga, instala lo que falte (Node 20+, Python 3.9+, FFmpeg) y lo comprueba. Para ver que todo funciona sin dibujar nada, pídele la demo del rey Midas.

## Qué trae

- Guion y propuesta de planos que apruebas antes de dibujar.
- Encargos de dibujo por plano, con su texto y las referencias que hay que adjuntar.
- Subtítulos, efectos, transiciones y 6 músicas del estilo, sin conexión.
- Voz en español gratis y en local con Qwen3-TTS (`scripts/voz_qwen.py`).
- Render final en MP4, 9:16 o 16:9.

## Requisitos

- Claude Code.
- Windows probado; Mac y Linux sin probar.
- Para la voz gratis: tarjeta gráfica NVIDIA con 8 GB o más. Sin ella, todo lo demás funciona igual.

## Crédito

Estilo y código de [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director), licencia MIT (ver `LICENSE`). Sonidos con licencias CC-BY, con sus créditos en `assets/b-audio-library/CREDITS.md`. Fuentes con licencia OFL en `assets/fonts/`.

Adaptación al español, arreglos para Windows y empaquetado: Índigo Prompt Studio.
