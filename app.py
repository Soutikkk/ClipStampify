"""
Video Watermarker — Flask Web App
Adds text watermark overlay to uploaded MP4 videos using moviepy.
"""

import os
import uuid
from flask import Flask, render_template, request, send_file, jsonify
from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip

app = Flask(__name__)

# Folders for uploads and processed outputs
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
OUTPUT_FOLDER = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"mp4"}


def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    """Render the main page."""
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    """Handle video upload, add watermark, and return the processed file."""

    # --- Validate inputs ---
    if "video" not in request.files:
        return jsonify({"error": "No video file uploaded."}), 400

    file = request.files["video"]
    watermark_text = request.form.get("watermark", "").strip()

    if file.filename == "":
        return jsonify({"error": "No file selected."}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Invalid file format. Only MP4 is allowed."}), 400

    if not watermark_text:
        return jsonify({"error": "Please enter watermark text."}), 400

    # --- Save the uploaded video ---
    unique_id = uuid.uuid4().hex[:8]
    input_filename = f"{unique_id}_input.mp4"
    output_filename = f"{unique_id}_watermarked.mp4"

    input_path = os.path.join(UPLOAD_FOLDER, input_filename)
    output_path = os.path.join(OUTPUT_FOLDER, output_filename)

    file.save(input_path)

    try:
        # --- Process video with moviepy ---
        video = VideoFileClip(input_path)

        # Create the watermark text clip
        txt_clip = (
            TextClip(
                watermark_text,
                fontsize=28,
                color="white",
                font="Arial",
                stroke_color="black",
                stroke_width=1,
            )
            .set_duration(video.duration)
            .set_position(("right", "bottom"))
            .margin(right=15, bottom=15, opacity=0)
            .set_opacity(0.6)
        )

        # Composite: original video + watermark overlay
        result = CompositeVideoClip([video, txt_clip])

        # Write the output video
        result.write_videofile(
            output_path,
            codec="libx264",
            audio_codec="aac",
            logger="bar",
        )

        # Clean up moviepy resources
        video.close()
        result.close()

        # Remove the original upload to save space
        os.remove(input_path)

        return jsonify({"success": True, "filename": output_filename})

    except Exception as e:
        # Clean up on failure
        if os.path.exists(input_path):
            os.remove(input_path)
        if os.path.exists(output_path):
            os.remove(output_path)
        return jsonify({"error": f"Processing failed: {str(e)}"}), 500


@app.route("/download/<filename>")
def download(filename):
    """Serve the processed watermarked video for download."""
    file_path = os.path.join(OUTPUT_FOLDER, filename)

    if not os.path.exists(file_path):
        return jsonify({"error": "File not found."}), 404

    return send_file(file_path, as_attachment=True, download_name=filename)


if __name__ == "__main__":
    app.run(debug=True)
