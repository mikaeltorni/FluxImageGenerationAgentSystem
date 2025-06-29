import os

def read_md_file(filename):
    # Get the directory where FileTools.py is located (scripts/)
    current_script_dir = os.path.dirname(os.path.abspath(__file__))
    # Go up one level to get to the project root
    project_root = os.path.dirname(current_script_dir)
    # The prompts are in data/prompts/ relative to project root
    prompts_dir = os.path.join(project_root, 'data', 'prompts')
    with open(os.path.join(prompts_dir, filename), 'r') as file:
        return file.read().strip()