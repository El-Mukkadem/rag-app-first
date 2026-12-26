import os

from .BaseController import BaseController
from fastapi import UploadFile
from .ProjectController import ProjectController
from models import ResponseEnums
import re 

class DataController(BaseController):
        def __init__(self):
            super().__init__()
            self.size_scale = 1024 * 1024  # 1 MB in bytes

        def validate_uploaded_file(self, file: UploadFile):
              # Implementation for validating the uploaded file
            if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
                return False, ResponseEnums.FILE_TYPE_NOT_ALLOWED.value
            if file.size > self.app_settings.FILE_MAX_SIZE_MB * self.size_scale:
                return False, ResponseEnums.FILE_SIZE_EXCEEDED.value

            return True, ResponseEnums.FILE_UPLOAD_SUCCESS.value

        def get_unique_filepath(self, filename: str, project_id: str):
                """
                Generate a unique filepath in the specified directory.
                If the filepath already exists, append a number to make it unique.
                """
                random_filename = self.generate_random_str()
                project_dir_path = ProjectController().get_project_path(project_id=project_id)
                cleaned_filename = self.get_clean_filename(filename)

                new_file_path = os.path.join(project_dir_path, random_filename + "_" + cleaned_filename)

                while os.path.exists(new_file_path):
                    random_filename = self.generate_random_str()
                    new_file_path = os.path.join(project_dir_path, random_filename + "_" + cleaned_filename)

                return new_file_path, random_filename + "_" + cleaned_filename


        def get_clean_filename(self, filename: str):
                """
                Clean the filename by removing unwanted characters.
                """
                cleaned_filename = re.sub(r'[^\w.]', '',filename.strip())

                '''
                Remove any leading or trailing whitespace and replace spaces with underscores.'''
                return cleaned_filename.replace(' ', '_')