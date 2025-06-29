from scripts.AgentFactory import AgentFactory
from scripts.ModelFactory import ModelFactory

from data.AgentTools import generate_image

project_manager = AgentFactory.create_agent(
    "Project_Manager",
    'project_manager_task.md',
    ModelFactory.get_model("gpt4.1nano_deterministic"),
    code_execution_config=False,
    human_input_mode="NEVER",
    is_termination_msg="TERMINATE",
)

prompt_engineer = AgentFactory.create_agent(
    "Prompt_Engineer",
    'prompt_engineer_task.md',
    ModelFactory.get_model("gpt4.1nano_creative"),
    human_input_mode="NEVER",
    code_execution_config=False,
)

content_creator = AgentFactory.create_agent(
    "Content_Creator",
    'content_creator_task.md',
    ModelFactory.get_model("gpt4.1nano_creative"),
    code_execution_config=False,
)

digital_artist = AgentFactory.create_tool_usage_agent(
    "Digital_Artist",
    'digital_artist_task.md',
    ModelFactory.get_model("gpt4.1nano_deterministic"),
    function_map={"generate_image": generate_image},
    register_functions={
        generate_image: {
            'for_execution': True,
            'for_llm': True,
            'name': 'generate_image',
            'description': 'Generate an image based on the given prompt and save the content.'
        }
    },
    human_input_mode="NEVER",
    max_consecutive_auto_reply=10,
    code_execution_config={
        "last_n_messages": 3,
        "work_dir": "temp",
        "use_docker": False,
    },
)