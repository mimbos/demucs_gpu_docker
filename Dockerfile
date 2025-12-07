FROM nvidia/cuda:12.1.0-runtime-ubuntu22.04

# Basic tools
RUN apt-get update && apt-get install -y \
    python3 python3-pip ffmpeg git soundstretch \
    && rm -rf /var/lib/apt/lists/*

# Make python3 the default "python"
RUN update-alternatives --install /usr/bin/python python /usr/bin/python3 1

# Install PyTorch with CUDA support (for modern GPUs like RTX 4070)
RUN pip install --no-cache-dir \
    torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Install Demucs v4 from PyPI
RUN pip install --no-cache-dir demucs

WORKDIR /workspace
