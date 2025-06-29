import sys
import os
import argparse

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.AgentSystemInitiator import run_agent_system
from scripts.ModelFactory import ModelFactory

from config.image_config import TOPIC

# Set up command line argument parsing
parser = argparse.ArgumentParser(description='Run the Agent System.')
parser.add_argument('--count', type=int, help='Number of iterations to run. If not provided, runs indefinitely.')
args = parser.parse_args()

# Create models
ModelFactory.create_model("gpt4.1nano_deterministic", "gpt-4.1-nano-2025-04-14", temperature=0)
ModelFactory.create_model("gpt4.1nano_creative", "gpt-4.1-nano-2025-04-14", temperature=0.5)

# Import agents after ModelFactory initialization
from data.agents import project_manager, prompt_engineer, content_creator, digital_artist

initial_message = f"Create images on {TOPIC}"

# Run the agent system
run_agent_system(
    agents=[project_manager, prompt_engineer, content_creator, digital_artist],
    initiating_agent=project_manager,
    initial_message=initial_message,
    iterations=args.count,
    llm_config=ModelFactory.get_model("gpt4.1nano_deterministic")
)