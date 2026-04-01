import os
import zipfile

def create_zip(folder_path):
    zip_path = folder_path + ".zip"

    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_full_path = os.path.join(root, file)
                arcname = os.path.relpath(file_full_path, folder_path)
                zipf.write(file_full_path, arcname)

    return zip_path