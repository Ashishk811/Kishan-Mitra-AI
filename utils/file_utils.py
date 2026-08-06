import os
import shutil


class FileUtils:

    @staticmethod
    def save_upload(file, upload_folder):

        os.makedirs(upload_folder, exist_ok=True)

        file_path = os.path.join(upload_folder, file.filename)

        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(file.file, buffer)

        return file_path

    @staticmethod
    def delete_file(path):

        if os.path.exists(path):

            os.remove(path)