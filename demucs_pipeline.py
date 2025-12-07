"""
Demucs v4 GPU Pipeline
----------------------

Runs Demucs using the official Python entry point:

    demucs.separate.main([...])

Put audio files in ./input and run:

    python demucs_pipeline.py

Separated stems go into ./output/separated/<model>/<track>/
"""

from pathlib import Path
import shlex
import demucs.separate
import torch

# ==========================
# USER CONFIG
# ==========================

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")  # Demucs will create subfolders here

# Models from README:
#   htdemucs       (default hybrid transformer)
#   htdemucs_ft    (fine-tuned, slower but better)
#   htdemucs_6s    (adds guitar, piano)
#   hdemucs_mmi    (v3 hybrid demucs)
#   mdx, mdx_q, mdx_extra, mdx_extra_q
MODEL_NAME = "htdemucs"

# Device: "cuda" or "cpu"
# If you like, auto-detect:
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Save as mp3 or wav
USE_MP3 = False
MP3_BITRATE = 320  # kbps, if USE_MP3 = True

# Two-stems mode (e.g. karaoke)
#   None          → full stems
#   "vocals"      → vocals vs rest
#   "drums"/"bass"/"other"/"guitar"/"piano" depending on model
TWO_STEMS = None

# Quality/speed
SHIFTS = 10         # >1 improves quality but slower (use only on GPU)
OVERLAP = 0.25     # 0.1–0.25 typical
SEGMENT = None     # seconds; e.g. 8 or 10; None = default

# Parallel jobs for CPU (0 = auto)
JOBS = 0

# Process all files or only first
BATCH_MODE = True

# Allowed file types
VALID_EXTS = {".mp3", ".flac", ".wav", ".ogg", ".m4a"}


# ==========================
# FUNCTIONS
# ==========================

def find_audio_files():
    INPUT_DIR.mkdir(exist_ok=True)
    return sorted(
        f for f in INPUT_DIR.iterdir()
        if f.is_file() and f.suffix.lower() in VALID_EXTS
    )


def build_demucs_cmd(input_path: Path) -> str:
    """
    Build a demucs argument string as if you typed:

      demucs [options] "path/to/file"
    """
    parts = []

    # Output format
    if USE_MP3:
        parts.append("--mp3")
        parts.append(f"--mp3-bitrate {MP3_BITRATE}")

    # Two-stems
    if TWO_STEMS:
        parts.append(f"--two-stems {TWO_STEMS}")

    # Model
    parts.append(f"-n {MODEL_NAME}")

    # Device
    parts.append(f"-d {DEVICE}")

    # Overlap / shifts / segment
    if OVERLAP is not None:
        parts.append(f"--overlap {OVERLAP}")
    if SHIFTS is not None and SHIFTS > 1:
        parts.append(f"--shifts {SHIFTS}")
    if SEGMENT is not None:
        parts.append(f"--segment {SEGMENT}")

    # Jobs
    if JOBS and JOBS > 0:
        parts.append(f"-j {JOBS}")

    # Output directory
    parts.append(f"-o {OUTPUT_DIR}")

    # Input file (quoted)
    parts.append(f'"{input_path}"')

    return " ".join(str(p) for p in parts)


def separate_file(input_path: Path):
    print(f"\n🎵 Separating: {input_path.name}")

    cmd_str = build_demucs_cmd(input_path)
    print(f"  → demucs {cmd_str}")

    # Turn into list of args for demucs.separate.main()
    args = shlex.split(cmd_str)

    # Official pattern from README:
    # demucs.separate.main(["--mp3", "--two-stems", "vocals", "-n", "mdx_extra", "file.mp3"])
    demucs.separate.main(args)


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    files = find_audio_files()
    if not files:
        print("⚠️ No audio files found in ./input")
        return

    print("Found files:")
    for f in files:
        print(" •", f.name)

    if not BATCH_MODE:
        files = [files[0]]

    print(f"\nUsing model: {MODEL_NAME}")
    print(f"Using device: {DEVICE}")

    for f in files:
        separate_file(f)

    print("\n✅ Done! Check ./output/separated/ for stems.\n")


if __name__ == "__main__":
    main()
