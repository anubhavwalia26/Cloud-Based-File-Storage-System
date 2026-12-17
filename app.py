
import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "cloud_storage_secret"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    files = os.listdir(UPLOAD_FOLDER)
    return render_template("index.html", files=files)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if file and file.filename:
        filename = secure_filename(file.filename)
        if filename:
            file.save(os.path.join(UPLOAD_FOLDER, filename))
            flash("File uploaded successfully!")

    return redirect(url_for("home"))

@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

@app.route("/delete/<filename>", methods=["POST"])
def delete(filename):
    path = os.path.join(UPLOAD_FOLDER, filename)

    if os.path.isfile(path):
        os.remove(path)

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
