import autogen
from scripts.FileTools import read_md_file
from scripts.ToolFunctions import exec_sh

class AgentFactory:
    @classmethod
    def create_agent(cls, name, system_message_file, llm_config, **kwargs):
        if 'is_termination_msg' in kwargs and isinstance(kwargs['is_termination_msg'], str):
            termination_msg = kwargs.pop('is_termination_msg')
            kwargs['is_termination_msg'] = lambda x: x.get("content", "").strip() == termination_msg

        return autogen.AssistantAgent(
            name=name,
            system_message=read_md_file(system_message_file),
            llm_config=llm_config,
            **kwargs
        )

    @classmethod
    def create_tool_usage_agent(cls, name, system_message_file, llm_config, function_map, register_functions=None, **kwargs):
        agent = autogen.UserProxyAgent(
            name=name,
            system_message=read_md_file(system_message_file),
            llm_config=llm_config,
            function_map=function_map,
            **kwargs
        )

        # Register exec_sh for all tool usage agents
        autogen.agentchat.register_function(
            exec_sh,
            caller=agent,
            executor=agent,
            name="sh",
            description="run a shell script and return the execution result.",
        )

        if register_functions:
            for func, details in register_functions.items():
                if details.get('for_execution', False):
                    agent.register_for_execution()(func)
                if details.get('for_llm', False):
                    agent.register_for_llm(
                        name=details.get('name', func.__name__),
                        description=details.get('description', '')
                    )(func)
                if details.get('register_function', False):
                    autogen.agentchat.register_function(
                        func,
                        caller=agent,
                        executor=agent,
                        name=details.get('name', func.__name__),
                        description=details.get('description', ''),
                    )

        return agent