# FluxImageGenerationAgentSystem — FLUX.1 Text-to-Image Agent

[![Last commit](https://img.shields.io/github/last-commit/mikaeltorni/FluxImageGenerationAgentSystem)](https://github.com/mikaeltorni/FluxImageGenerationAgentSystem/commits/master)
[![Commit activity](https://img.shields.io/github/commit-activity/m/mikaeltorni/FluxImageGenerationAgentSystem)](https://github.com/mikaeltorni/FluxImageGenerationAgentSystem/graphs/commit-activity)
[![Issues](https://img.shields.io/github/issues/mikaeltorni/FluxImageGenerationAgentSystem)](https://github.com/mikaeltorni/FluxImageGenerationAgentSystem/issues)

FluxImageGenerationAgentSystem is a Python FLUX.1 text-to-image agent that orchestrates local diffusion generation for developers with NVIDIA GPUs.

![Diagram showing a text request passing through the FLUX.1 agent roles and CUDA Diffusers pipeline into a saved image](docs/generation-flow.svg)

It pairs Black Forest Labs' FLUX.1 diffusion models with an LLM agent that
interprets requests, crafts prompts, and orchestrates the image pipeline through
Hugging Face Diffusers and CUDA.

> Note: an experiment from September 2024 exploring agentic image-generation
> systems (the text models have since been updated).

## Quickstart

Clone the project before creating the Conda environment:

```bash
git clone --depth 1 https://github.com/mikaeltorni/FluxImageGenerationAgentSystem.git
cd FluxImageGenerationAgentSystem
```

With Conda installed, prepare the Python environment and install the project
dependencies:

```bash
conda create --name fluxgen python=3.12.4 -y
conda activate fluxgen
pip install --no-cache-dir -r requirements.txt
```

Configure `OPENAI_API_KEY`, install a compatible NVIDIA driver and CUDA
toolkit, request access to the gated FLUX.1-dev model, then run `python3 main.py`.

For a single test generation, run the agent once and list the saved PNG result:

```bash
python3 main.py --count 1
find output -type f -name '*.png' -print
```

## FLUX.1 Text-to-Image Agent Features

- **Agent-driven prompting** — an LLM agent turns natural-language requests into
  optimized FLUX prompts (capped for concise, focused generations).
- **FLUX.1-dev image generation** — local inference through Hugging Face
  Diffusers with GPU acceleration.
- **Tool-using agent architecture** — modular agent factory, tools, memory
  management, and inference pipeline.
- **Automatic output management** — generated images are saved and organized on
  disk.

## Architecture

- `config/` — configuration modules: `image_config.py`, `image_models_config.py`,
  and `program_config.py`.
- `scripts/` — core system: `AgentFactory.py` / `AgentSystemInitiator.py` (agent
  setup), `ModelFactory.py` / `InferencePipeline.py` (FLUX model loading and
  generation), `ToolFunctions.py` / `FileTools.py` (agent tools), `MemoryManager.py`
  (conversation memory), and `ImageSaver.py` / `OutputManager.py` (saving output).
- `main.py` — application entry point.

## Contents

- [Quickstart](#quickstart)
- [FLUX.1 Text-to-Image Agent Features](#flux1-text-to-image-agent-features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Installation](#installation)
- [Model Access Configuration](#model-access-configuration)
- [Running the FLUX.1 Text-to-Image Agent](#running-the-flux1-text-to-image-agent)

---

## Prerequisites

Before getting started, ensure you have the following:

### 1. OpenAI API Key

- Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
- Set up the `OPENAI_API_KEY` environment variable

### 2. CUDA Toolkit (Required for GPU acceleration)

- Download and install CUDA 12.4.0 from [NVIDIA Developer](https://developer.nvidia.com/cuda-12-4-0-download-archive)
- Ensure your system has compatible NVIDIA GPU drivers

### 3. Conda Package Manager

- Download and install Miniconda from [Anaconda](https://www.anaconda.com/download)
- This will be used to manage Python environments and dependencies

---

## Environment Setup

### 1. Open Terminal

- **Windows**: Open the Anaconda Prompt terminal
- **macOS/Linux**: Use your terminal with conda configured

### 2. Navigate to Project Directory

```bash
cd path/to/FluxImageGenerationAgentSystem
```

### 3. Create Conda Environment

```bash
conda create --name fluxgen python=3.12.4 -y
```

### 4. Activate Environment

```bash
conda activate fluxgen
```

---

## Installation

Install all required dependencies using pip:

```bash
pip install --no-cache-dir -r requirements.txt
```

---

## Model Access Configuration

### Accessing the Gated Model: `black-forest-labs/FLUX.1-dev` on Hugging Face

To use this model, follow these steps:

#### 1. Request Access

- Visit the [FLUX.1-dev model page on Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-dev)
- Click the **"Request Access"** button (if available)
- Wait for approval from the model owner

#### 2. Log In to Hugging Face

- If you don't have an account, [sign up here](https://huggingface.co/join)
- Log in to your Hugging Face account

#### 3. Get Your Access Token

- Go to your [Hugging Face settings](https://huggingface.co/settings/tokens)
- Click **"New token"** to generate a token (choose "Read" access)
- Copy the generated token

#### 4. Authenticate in Your Environment

##### Using the CLI

```bash
huggingface-cli login
```

Paste your token when prompted.

---

## Running the FLUX.1 Text-to-Image Agent

Once all setup steps are complete, start the application:

```bash
python3 main.py
```

**Note**: Make sure your system meets all hardware requirements for running FLUX models, including sufficient GPU memory and CUDA compatibility.

## Configuration

Set `OPENAI_API_KEY` in the active Conda environment. The application starts
with the image topic defined in `config/image_config.py`; `--count N` limits
the number of agent iterations, while omitting it keeps the loop running until
interrupted.

## FLUX.1 Text-to-Image Agent FAQ

### What does FluxImageGenerationAgentSystem generate?

It generates images with the FLUX.1-dev diffusion model after an OpenAI-powered
agent turns the initial topic into a focused image prompt. The output manager
writes generated files under the ignored `output/` directory.

### Do I need an NVIDIA GPU?

Yes for the documented local FLUX workflow. The project is configured for CUDA
inference and does not promise a CPU-only fallback.

### Why must I request access to FLUX.1-dev?

The Hugging Face model is gated. Your account must be approved and authenticated
with `huggingface-cli login` before Diffusers can download the model weights.

### Which command starts the agent system?

Run `python3 main.py` after the API key, CUDA environment, and model access are
configured. Add `--count 1` to run one iteration and exit.

### Is this the official FLUX inference repository?

No. It is an independent experiment that combines an LLM prompt agent with a
local FLUX.1 Diffusers pipeline; the official model repositories remain the
authoritative source for model weights and licensing.

## Contributing

Document hardware or dependency assumptions with reproducible commands, keep
API keys out of commits, and include a short validation note with changes.
Because generation requires a gated model and CUDA hardware, contributors
should state when a check could only be performed by inspection.

## License

See [LICENSE.md](LICENSE.md) for the repository's license and third-party model
terms.
