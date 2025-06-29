import gc
import torch

class MemoryManager:
    @staticmethod
    def flush():
        gc.collect()
        torch.cuda.empty_cache()