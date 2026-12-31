#!/bin/bash
# Installs the two free voice models into tools/voice/env and tools/voice/models (about 12 GB). Needs: uv or python3.12, ffmpeg, huggingface.co reachable. No account, no credits.
set -e; cd "$(dirname "$0")"; mkdir -p models
command -v uv >/dev/null || pip install uv
[ -d env ] || uv venv -p python3.12 env
uv pip install -q -p env/bin/python qwen-tts==0.1.1 faster-whisper==1.2.1 librosa soundfile safetensors onnx ml_dtypes "setuptools<81"
# chatterbox asks for older versions of what qwen-tts already brought: take it alone, with only the parts it is missing
uv pip install -q -p env/bin/python --no-deps chatterbox-tts==0.1.7 s3tokenizer==0.3.0 conformer==0.3.2 diffusers==0.35.2 resemble-perth==1.0.1 omegaconf==2.4.0 antlr4-python3-runtime==4.9.3 pyloudnorm==0.2.0 importlib_metadata zipp future
get(){ until curl -sfSL -C - -o "models/$2/$3.part" "https://huggingface.co/$1/resolve/main/$3"; do echo "waiting for huggingface ($3)"; sleep 30; done; mv "models/$2/$3.part" "models/$2/$3"; echo "got $3"; }
mkdir -p models/chatterbox; for f in ve.safetensors t3_cfg.safetensors s3gen.safetensors tokenizer.json conds.pt; do [ -s models/chatterbox/$f ] || get ResembleAI/chatterbox chatterbox $f; done
echo "READY. The acting model (Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign, 4.3 GB) is fetched by itself the first time act.py runs."
