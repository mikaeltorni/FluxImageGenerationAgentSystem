import os

def read_md_file(filename):
    current_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    repo_name = os.path.basename(current_dir)
    prompts_dir = os.path.join(current_dir, repo_name, 'data', 'prompts')
    with open(os.path.join(prompts_dir, filename), 'r') as file:
        return file.read().strip()