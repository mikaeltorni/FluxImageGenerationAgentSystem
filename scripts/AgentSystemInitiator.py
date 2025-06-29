import autogen
from typing import List, Optional

def run_agent_system(
    agents: List[autogen.ConversableAgent],
    initiating_agent: autogen.ConversableAgent,
    initial_message: str,
    iterations: Optional[int] = None,
    llm_config: dict = None
):
    """
    Initialize and run the agent system.

    :param agents: List of agents to participate in the group chat
    :param initiating_agent: The agent that will initiate the chat
    :param initial_message: The message to start the conversation
    :param iterations: Number of iterations to run (None for indefinite)
    :param llm_config: Configuration for the language model
    """
    iteration = 0
    while iterations is None or iteration < iterations:
        groupchat = autogen.GroupChat(agents=agents, messages=[])
        manager = autogen.GroupChatManager(groupchat=groupchat, llm_config=llm_config)

        initiating_agent.initiate_chat(
            manager,
            message=initial_message,
        )
        
        print(f"Completed iteration {iteration}")
        iteration += 1

        if iterations is not None and iteration >= iterations:
            print(f"Reached specified count of {iterations} iterations. Exiting.")
            break