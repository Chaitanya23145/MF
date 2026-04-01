import os
from werkzeug.utils import secure_filename

def save_uploaded_file(file, upload_folder):
    # Safe filename
    filename = secure_filename(file.filename)

    # Full path
    file_path = os.path.join(upload_folder, filename)

    # Save file
    file.save(file_path)

    return file_path