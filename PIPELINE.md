# Production notes · Windows CPU pilot

Run from the project root. Read AGENTS.md, BRAND.md, TASKS.md and REVIEW.md after each fast-forward pull. Keep the master artwork and exports local.

1. Use a dedicated Python 3.12 environment. Install requirements.txt, then install kokoro-onnx==0.6.1 with --no-deps. The working CPU setup used phonemizer-fork 3.3.2 in place of the declared phonemizer>=3.4. This is a tested local workaround with a packaging mismatch. Do not install both into the same namespace.
2. From [model files v1.0](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) place kokoro-v1.0.int8.onnx as model.onnx and voices-v1.0.bin as voices.bin. Supply a locally cleared 4:5 cover.png with a dark top quarter. Original master stays local. Use Windows Georgia, Arial and Consolas. No font binaries distributed.
3. Edit the pages, chart and palette in render.py, speech in lines.txt, corresponding scenes and caption normalization in film.py. Keep one speech line per scene. For this issue voice.py supplies explicit English phonemes for AI. Run python voice.py then python film.py. The latter imports render.py and regenerates all cards, contact sheets, audio and MP4. Back up approved outputs before rendering.
4. Check each card and Reel scene at phone scale, replay exported audio and verify full decode. The proof sheets are review aids. Check the actual target app overlay before release.

## Tool decisions

- Tested on Ryzen 3 2300U using Python, pypdf extraction, Pillow raster composition and NumPy graphics/audio. SVG is useful for more elaborate reusable vector diagrams. Direct drawing covered this chart. Discovery used primary arXiv papers and lab pages.
- Local [FFmpeg](https://ffmpeg.org/legal.html) GPL build encodes H.264 and AAC. Keep binaries outside Git. Use generated timing from each WAV clip plus a short gap for captions. [Whisper](https://github.com/openai/whisper) is a future transcription check for live audio.
- [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) Apache 2.0 model, MIT kokoro-onnx runtime, af_heart synthetic voice. Phonemizer and eSpeak use GPL-family licenses. No engine redistribution. Verify voice-specific provenance and commercial terms before commercial release. Original generated illustration and locally synthesized notes and ticks. No stock music. Confirm installed font usage rights for the delivery context.
- Alternatives evaluated on paper only. [Piper](https://github.com/OHF-Voice/piper1-gpl) GPL engine with individual voice terms. [Manim](https://github.com/ManimCommunity/manim) MIT for richer mathematical animation. [Remotion](https://www.remotion.dev/docs/license/pricing) has team-dependent terms. No comparative performance claims or extra installs.

## Proposed week

1. Review the historical METR carousel and accompanying copy.
2. Review the Reel and test a private mobile preview.
3. Explain selection effects using the February follow-up.
4. Screen a recent lab paper and a smaller independent study.
5. Verify the selected paper’s main result and uncertainty.
6. Make one chart and social draft after source review.
7. Review corrections, workload and available engagement data.

Use a local CSV queue with asset version, destination, owner approval, time zone and status. Require Anas’s approval of the precise copy, media and account before native scheduling. For later API use, independently confirm scopes and platform terms. Track reach, saves, completion and corrections from authorized aggregate exports. Never infer zero engagement from missing data.
