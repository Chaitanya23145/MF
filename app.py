
from flask import Flask, render_template, request, send_file
import os
from utils.file_handler import save_uploaded_file
from parser.schema_parser import parse_schema
from generator.api_generator import generate_api_project
from utils.zip_utils import create_zip

app = Flask(__name__)

# Config
UPLOAD_FOLDER = "uploads"
GENERATED_FOLDER = "generated_projects"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["GENERATED_FOLDER"] = GENERATED_FOLDER

# Ensure folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(GENERATED_FOLDER, exist_ok=True)

print("🔥 Flask app starting...")

# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Upload schema
@app.route("/upload", methods=["POST"])
def upload_file():
    if "schema" not in request.files:
        return "No file part", 400

    file = request.files["schema"]

    if file.filename == "":
        return "No selected file", 400

    try:
        file_path = save_uploaded_file(file, app.config["UPLOAD_FOLDER"])

        # Parse schema
        tables = parse_schema(file_path)

        if not tables:
            return "Invalid or empty schema", 400

        # Save in memory
        app.config["PARSED_SCHEMA"] = tables

        return render_template("preview.html", tables=tables)

    except Exception as e:
        print("❌ Error:", e)
        return f"Error processing file: {str(e)}", 500


# Generate API
@app.route("/generate", methods=["POST"])
def generate():
    try:
        tables = app.config.get("PARSED_SCHEMA")

        if not tables:
            return "No schema found. Upload first.", 400

        project_path = generate_api_project(
            tables, app.config["GENERATED_FOLDER"]
        )

        zip_path = create_zip(project_path)

        return send_file(zip_path, as_attachment=True)

    except Exception as e:
        print("❌ Error:", e)
        return f"Error generating API: {str(e)}", 500


# Docs page
@app.route("/docs")
def docs():
    return render_template("docs.html")


# Run server
if __name__ == "__main__":
    app.run(debug=True, port=5000)