import os
import json
import re

from config.program_config import IMAGE_DB_FILE

class OutputManager:
    def __init__(self, base_output_dir="output"):
        self.base_output_dir = base_output_dir
        self.db_file = os.path.join(base_output_dir, IMAGE_DB_FILE)
        self.production_number = self._get_next_production_number()

    def _get_next_production_number(self):
        if not os.path.exists(self.db_file):
            self._update_main_database(1)
            return 1
        with open(self.db_file, 'r') as f:
            data = json.load(f)
        next_number = data['production_number_count'] + 1
        self._update_main_database(next_number)
        return next_number

    def _sanitize_filename(self, filename):
        sanitized = re.sub(r'[^\w\-_\. ]', '_', filename)
        return sanitized

    def _truncate_string(self, string, max_length=50):
        truncated = string[:max_length] if len(string) > max_length else string
        return truncated

    def get_image_folder(self, prompt, height, width, guidance_scale, num_inference_steps):
        prompt_part = self._truncate_string(prompt.split('.')[0])
        folder_name = f"{self.production_number:04d}_{self._sanitize_filename(prompt_part)}_{height}x{width}_gs{guidance_scale}_steps{num_inference_steps}"
        folder_path = os.path.join(self.base_output_dir, folder_name)
        os.makedirs(folder_path, exist_ok=True)
        return folder_path

    def update_database(self, image_info):
        folder_path = os.path.dirname(image_info['file_path'])
        db_file = os.path.join(folder_path, f'data_{self.production_number:04d}.json')

        if not os.path.exists(db_file):
            data = []
        else:
            with open(db_file, 'r') as f:
                data = json.load(f)
        
        # Remove file_path from image_info
        image_info_copy = image_info.copy()
        image_info_copy.pop('file_path', None)
        data.append(image_info_copy)
        
        with open(db_file, 'w') as f:
            json.dump(data, f, indent=2)

    def _update_main_database(self, production_number):
        data = {'production_number_count': production_number}
        with open(self.db_file, 'w') as f:
            json.dump(data, f, indent=2)

    def get_production_number(self):
        return self.production_number