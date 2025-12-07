````{"variant":"standard","title":"Demucs GPU Docker Image README","id":"48592"}
# Demucs GPU Docker

Run Demucs v4 (Hybrid Transformer) with GPU acceleration inside Docker. No local Python or CUDA setup needed—just Docker with an NVIDIA GPU.

---

## Features

- CUDA 12.1 runtime
- PyTorch (GPU build `cu121`)
- Demucs v4 CLI and Python API
- ffmpeg and audio tooling
- Ready for VS Code Dev Containers

---

## Requirements

- Windows, macOS, or Linux with Docker installed
- NVIDIA GPU + NVIDIA Container Toolkit (for `--gpus all`)
- Enough disk space to store models and stems

---

## Quick Start

Create folders and run separation with the published image. On Windows PowerShell:

```powershell
# Create folders
New-Item -ItemType Directory -Force input | Out-Null
New-Item -ItemType Directory -Force output | Out-Null

# Run Demucs on a single file (replace with your file)
docker run --rm --gpus all \
  -v "$PWD/input:/workspace/input" \
  -v "$PWD/output:/workspace/output" \
  mimbos/demucs-gpu:latest \
  python -m demucs -n htdemucs -d cuda -o output "input/your_song"
```

Separated stems will appear under `output/`.

---

## Build Locally (optional)

If you prefer building the image from this repo:

```powershell
# Build the image from the provided Dockerfile
docker build -t demucs-gpu-local:latest .

# Run using the locally built image
docker run --rm --gpus all \
  -v "$PWD/input:/workspace/input" \
  -v "$PWD/output:/workspace/output" \
  demucs-gpu-local:latest \
  python -m demucs -n htdemucs -d cuda -o output "input/your_song.mp3"
```

---

## VS Code Dev Container

Use a dev container for an interactive environment. Create `.devcontainer/devcontainer.json`:

```json
{
  "name": "Demucs GPU Devcontainer",
  "image": "mimbos/demucs-gpu:latest",
  "runArgs": ["--gpus=all"],
  "workspaceFolder": "/workspace",
  "workspaceMount": "source=${localWorkspaceFolder},target=/workspace,type=bind",
  "customizations": {
    "vscode": {
      "extensions": ["ms-python.python"]
    }
  }
}
```

In VS Code, choose “Reopen in Container”. Then:

```bash
python demucs_pipeline.py
```

Place audio files into `input/`; stems are written to `output/`.

---

## Pipeline Script

The repo includes `demucs_pipeline.py` for batch processing. Example inside the container:

```bash
python demucs_pipeline.py
```

---

## Python API Example (inside container)

```python
import demucs.separate
demucs.separate.main(["-n", "htdemucs", "-d", "cuda", "input/song.mp3"])
```

---

## Supported Stems

- vocals
- drums
- bass
- other
- optional: guitar, piano (with 6-source models)

---

## Project Layout

```
Dockerfile
demucs_pipeline.py
input/
output/
README.md
```

---

## Troubleshooting

- GPU not detected: Verify NVIDIA drivers and install the NVIDIA Container Toolkit.
- Permission issues on Windows: Use PowerShell and quote paths as shown.
- Slow first run: Model weights download on first execution; subsequent runs are faster.
- CPU-only run: Remove `--gpus all` and use `-d cpu` with Demucs, but it is much slower.

---

## Credits

- Demucs by Facebook Research: https://github.com/facebookresearch/demucs](https://github.com/adefossez/demucs

````
