# fluxGen

set up OPENAI_API_KEY environment variable, get from  https://platform.openai.com/api-keys

Download miniconda from: https://www.anaconda.com/download

Open the anaconda prompt terminal (or setup conda to your favorite cmd)

cd to the project folder

conda create --name fluxgen python=3.12.4 -y
conda activate fluxgen
pip install --no-cache-dir -r requirements.txt

python main.py
