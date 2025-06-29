import time
import random
import os
import emoji
import json

from FluxImageGenerationAgentSystem.scripts.MemoryManager import MemoryManager
from FluxImageGenerationAgentSystem.scripts.InferencePipeline import InferencePipeline
from FluxImageGenerationAgentSystem.scripts.ImageSaver import ImageSaver
from FluxImageGenerationAgentSystem.config.image_config import IMAGE_HEIGHT, IMAGE_WIDTH, GUIDANCE_SCALE, NUM_INFERENCE_STEPS
from FluxImageGenerationAgentSystem.config.program_config import OUTPUT_DIR, IMAGE_DB_FILE

def generate_image(prompt: str, description: str, hashtags: str) -> str:
    """Generates an image based on the given prompt and saves the content"""
    try:
        MemoryManager.flush()
        inference_pipeline = InferencePipeline()
        height = IMAGE_HEIGHT
        width = IMAGE_WIDTH
        guidance_scale = GUIDANCE_SCALE
        num_inference_steps = NUM_INFERENCE_STEPS
        seed = random.randint(0, 2**32 - 1)
        print("seed set as: " + str(seed))

        start_time = time.time()
        image = inference_pipeline.inference(
            prompt,
            height=height,
            width=width,
            guidance_scale=guidance_scale,
            num_inference_steps=num_inference_steps,
            seed=seed
        )
        execution_time = time.time() - start_time

        # Ensure the output directory exists
        os.makedirs(OUTPUT_DIR, exist_ok=True)

        # Create or load the image database
        db_path = os.path.join(OUTPUT_DIR, IMAGE_DB_FILE)
        if not os.path.exists(db_path):
            with open(db_path, 'w') as f:
                json.dump({"production_number_count": 0}, f)

        with open(db_path, 'r+') as f:
            data = json.load(f)
            production_number = data["production_number_count"] + 1
            data["production_number_count"] = production_number
            f.seek(0)
            json.dump(data, f)
            f.truncate()

        image_path = ImageSaver.save_image(image, execution_time, seed, prompt, height, width, guidance_scale, num_inference_steps)        
        content_filename = os.path.splitext(os.path.basename(image_path))[0] + "_content.md"
        content_dir = os.path.dirname(image_path)
        content_file_path = os.path.join(content_dir, content_filename)
        
        description = emoji.emojize(description)
        hashtags = emoji.emojize(hashtags)
        
        content = f"""# DESCRIPTION
{description}

# HASHTAGS
{hashtags}
"""
        try:
            with open(content_file_path, "w", encoding="utf-16") as f:
                content = content.encode("utf-16", "surrogatepass").decode("utf-16")
                f.write(content)
        except Exception as write_error:
            return f"Image generated and saved to: {image_path}. Error saving content: {str(write_error)}. Execution time: {execution_time:.2f} seconds"
        
        return f"Image generated and saved to: {image_path}. Content saved to: {content_file_path}. Execution time: {execution_time:.2f} seconds"
    except Exception as e:
        return f"Error generating image: {str(e)}"
