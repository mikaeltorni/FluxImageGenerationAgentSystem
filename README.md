# FluxImageGenerationAgentSystem

An **AI-powered text-to-image generation system** that pairs Black Forest Labs'
**FLUX.1 diffusion models** with an **LLM agent** that interprets requests,
crafts prompts, and orchestrates the image pipeline. Runs FLUX locally on an
NVIDIA GPU (CUDA) via Hugging Face Diffusers, driven by an OpenAI-powered agent.

> Note: an experiment from September 2024 exploring agentic image-generation
> systems (the text models have since been updated).

**Topics:** flux · text-to-image · diffusion-models · image-generation ·
ai-agents · llm-orchestration · huggingface-diffusers · stable-diffusion ·
openai · cuda · pytorch · python

## Features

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

## Table of Contents

- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Installation](#installation)
- [Model Access Configuration](#model-access-configuration)
- [Running the Application](#running-the-application)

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

- Visit the model page: [https://huggingface.co/black-forest-labs/FLUX.1-dev](https://huggingface.co/black-forest-labs/FLUX.1-dev)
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

## Running the Application

Once all setup steps are complete, start the application:

```bash
python main.py
```

**Note**: Make sure your system meets all hardware requirements for running FLUX models, including sufficient GPU memory and CUDA compatibility.
