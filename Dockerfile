# Cached ManimCE 0.22 + Whisper + FFmpeg Base Image for GitHub Actions
FROM python:3.11-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# 1. System dependencies (cached layer: Cairo, Pango, FFmpeg, LaTeX for MathTex)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    pkg-config \
    ffmpeg \
    sox \
    libcairo2-dev \
    libpango1.0-dev \
    libglib2.0-0 \
    libgl1 \
    libffi-dev \
    libssl-dev \
    fonts-dejavu-core \
    fonts-liberation \
    fonts-lohit-deva \
    texlive-latex-base \
    texlive-latex-recommended \
    texlive-latex-extra \
    texlive-fonts-recommended \
    texlive-science \
    dvisvgm \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# 2. Install Python dependencies first (keeps Docker layer cache warm across script edits)
COPY requirements.txt /workspace/requirements.txt
RUN pip install --upgrade pip && pip install -r /workspace/requirements.txt

# 3. Verify core binaries at build time
RUN python -m manim --version && ffmpeg -version | head -n 1

# NOTE: Do NOT set ENTRYPOINT ["/bin/bash", "-c"] — GitHub Actions `container:` jobs require default entrypoint!
CMD ["/bin/bash"]
