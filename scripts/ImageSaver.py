import os
from FluxImageGenerationAgentSystem.scripts.OutputManager import OutputManager

class ImageSaver:
    @staticmethod
    def save_image(image, execution_time, seed, prompt, height, width, guidance_scale, num_inference_steps):
        output_manager = OutputManager()
        folder_path = output_manager.get_image_folder(prompt, height, width, guidance_scale, num_inference_steps)
        
        production_number = output_manager.get_production_number()
        filename = f"image_{production_number:04d}_{seed}.png"
        file_path = os.path.join(folder_path, filename)
        
        image.save(file_path)
        
        image_info = {
            "production_number": production_number,
            "prompt": prompt,
            "height": height,
            "width": width,
            "guidance_scale": guidance_scale,
            "num_inference_steps": num_inference_steps,
            "seed": seed,
            "execution_time": execution_time,
            "file_path": file_path
        }
        
        output_manager.update_database(image_info)

        return file_path