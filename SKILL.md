---
name: historias-mitologia-stickman
description: "Convierte una idea, un tema o un guion en una historia animada estilo mitología griega (dibujo 2D con contorno marrón, brazos finos de palote, manos redondas) en vídeo MP4 16:9 o 9:16: guion, propuesta de planos, encargos de dibujo con referencias, subtítulos, sonidos y render local. Úsala cuando pidan «anima esta historia», «vídeo de mitología», «historia de dioses griegos» o «estilo Zeus»."
---

# Historias de mitología (estilo B8)

Estilo B8 «Greek Mythology» separado del pack Stickman Video Director de kaomei (licencia MIT, ver `LICENSE`). Solo trae este estilo: guiones, propuesta de planos, encargos de dibujo, subtítulos, biblioteca de sonidos y render local.

## Antes de empezar
- Lee [la guía B8](references/b8-greek-mythology.md), [el estándar aprobado](references/b8-approved-standard.md), [los controles de calidad](references/b8-visual-quality-gates.md) y [el flujo instalado](references/b8-installed-workflow.md). Para el motor de cámara y subtítulos: [guía de producción](references/b6-b8-cross-platform-production.md).
- Requisitos: Node 20 o superior, Python 3.9 o superior con `python -m pip install -r scripts/requirements-b8.txt`, y FFmpeg con libx264. Comprueba con `node scripts/autopilot.mjs doctor --style B8`.
- Windows y Mac: el lanzador busca Python solo (`py -3`, `python3`, `python`, saltando el alias de la Tienda). Si aun así no lo encuentra, indica la ruta con la variable `B8_PYTHON`.

## El camino, en orden
1. `node scripts/autopilot.mjs init /ruta/nueva-historia --style B8 --ratio 9:16` (o `16:9`). Crea el proyecto fuera de la skill.
2. Escribe con el usuario el guion y los planos en `project.json`. Nada de narración inventada: confirma la historia.
3. `proposal` y `keyposes` generan los tableros de propuesta; el usuario los revisa y se aprueban con `approve --stage proposal` y `approve --stage keyposes` con su mensaje real de conformidad ([tablero del director](references/b8-director-proposal-board.md)).
4. `prompts` exporta los encargos de dibujo: cada plano con su texto, su ancla de estilo y las referencias que hay que adjuntar. Claude no dibuja: los dibujos se hacen en una herramienta de imagen que acepte referencias (por ejemplo Google Flow, gratis), adjuntando las imágenes que indica cada encargo, y se guardan en el proyecto.
5. `validate`, `preview --seconds 5` (prueba corta) y, con la prueba aprobada, `render`. Revisión final con `validate --review`.
6. `deliver` copia el proyecto completo y verificable ([entrega local](references/b8-local-delivery.md)).
- Demo sin dibujar nada: `node scripts/autopilot.mjs demo --style B8 --output /ruta/nueva/midas.mp4` renderiza la historia de ejemplo del rey Midas.

## Sonido y voz
- Biblioteca offline de efectos, transiciones y 6 músicas del estilo: `node scripts/audio-library.mjs recommend --style B8 --beat opening` ([biblioteca](references/b-audio-library.md), [sistema de sonido](references/autopilot-sound-system.md)). Créditos y licencias en `assets/b-audio-library/`.
- Voz en español gratis y en local: `scripts/voz_qwen.py` (Qwen3-TTS). Elige sola: tarjeta NVIDIA (CUDA), Mac con chip Apple (MPS) o procesador (más lento). Instrucciones de instalación para Windows y Mac dentro del script.

## Calidad
- Controles de producción: [QA de producción](references/autopilot-production-qa.md) y [entrega completa](references/b-delivery-completeness.md).
- Pruebas del paquete: `node scripts/test-b8.mjs`.

Crédito: estilo y código de kaomei/stickman-video-director (MIT). Adaptación y empaquetado: Índigo Prompt Studio.
