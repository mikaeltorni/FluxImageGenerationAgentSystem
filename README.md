# fluxGen

set up OPENAI_API_KEY environment variable, get from  https://platform.openai.com/api-keys

download https://developer.nvidia.com/cuda-12-4-0-download-archive

Download miniconda from: https://www.anaconda.com/download

Open the anaconda prompt terminal (or setup conda to your favorite cmd)

cd to the project folder

conda create --name fluxgen python=3.12.4 -y
conda activate fluxgen
pip install --no-cache-dir -r requirements.txt

## Accessing the Gated Model: `black-forest-labs/FLUX.1-dev` on Hugging Face

To use this model, follow these steps:

### 1. Request Access

- Visit the model page: [https://huggingface.co/black-forest-labs/FLUX.1-dev](https://huggingface.co/black-forest-labs/FLUX.1-dev)
- Click the **"Request Access"** button (if available).
- Wait for approval from the model owner.

### 2. Log In to Hugging Face

- If you don't have an account, [sign up here](https://huggingface.co/join).
- Log in to your Hugging Face account.

### 3. Get Your Access Token

- Go to your [Hugging Face settings](https://huggingface.co/settings/tokens).
- Click **"New token"** to generate a token (choose "Read" access).
- Copy the generated token.

### 4. Authenticate in Your Environment

#### Using the CLI

```bash
huggingface-cli login
```
Paste your token when prompted.


python main.py
