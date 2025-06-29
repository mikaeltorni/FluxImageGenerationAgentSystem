from openai import OpenAI
import os

class ModelFactory:
    models = {}

    @classmethod
    def create_model(cls, name, model_name, temperature=0, max_tokens=16384, timeout=120):
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            raise ValueError("Please set the OPENAI_API_KEY environment variable")
        
        client = OpenAI(api_key=openai_api_key)
        
        model = {
            "cache_seed": None,
            "temperature": temperature,
            "config_list": [{
                "model": model_name,
                "api_key": openai_api_key,
                "base_url": "https://api.openai.com/v1",
            }],
            "timeout": timeout,
            "max_tokens": max_tokens,
        }
        
        cls.models[name] = model
        return model

    @classmethod
    def get_model(cls, name):
        return cls.models.get(name)