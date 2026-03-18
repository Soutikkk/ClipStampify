# 🎬 ClipStampify — Video Watermarker

A simple, beginner-friendly web app that lets you add **custom text watermarks** to your videos right from the browser. Built with **Python Flask** and **MoviePy**.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-3.1-000000?style=for-the-badge&logo=flask&logoColor=white" />
  <img src="https://img.shields.io/badge/MoviePy-1.0.3-FF6F00?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
</p>

---

## ✨ Features

- 📤 **Upload & Watermark** — Upload an MP4 video and overlay custom text in the bottom-right corner.
- ⬇️ **Instant Download** — Download the processed video straight from the browser.
- 🎨 **Futuristic UI** — Dark theme with neon accents, glassmorphism, and smooth animations.
- 🖱️ **Drag & Drop** — Drag your video file directly onto the upload area.
- ⏳ **Loading Indicator** — Animated spinner while the video is being processed.
- 🛡️ **Error Handling** — Clear error messages for missing files, invalid formats, or empty watermark text.

---

## 📂 Project Structure

```
ClipStampify/
├── app.py                 # Flask backend — upload, process, download
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # Frontend — form, drag-and-drop, spinner
└── static/
    └── style.css          # Dark/neon theme with animations
```

---

## 🚀 Getting Started

### Prerequisites

| Requirement | Notes |
|-------------|-------|
| **Python 3.8+** | [Download](https://www.python.org/downloads/) |
| **FFmpeg** | Required by MoviePy for video processing. [Install FFmpeg →](https://ffmpeg.org/download.html) or run `choco install ffmpeg` on Windows |

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Soutikkk/ClipStampify.git
cd ClipStampify

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Open **http://127.0.0.1:5000** in your browser — that's it! 🎉

---

## 🖥️ Usage

1. **Upload** — Click the upload area (or drag & drop) to select an MP4 video.
2. **Enter Text** — Type the watermark text you want overlaid on the video.
3. **Submit** — Hit **⚡ Add Watermark** and wait for processing.
4. **Download** — Click the download button once processing is complete.

---

## ⚙️ How It Works

```
Browser                           Flask Server
  │                                     │
  │  POST /upload                       │
  │  (video file + watermark text)      │
  │ ──────────────────────────────────► │
  │                                     │  1. Save uploaded MP4
  │                                     │  2. Create TextClip overlay
  │                                     │  3. Composite video + text
  │                                     │  4. Export watermarked MP4
  │  JSON { filename }                  │
  │ ◄────────────────────────────────── │
  │                                     │
  │  GET /download/<filename>           │
  │ ──────────────────────────────────► │
  │  ◄── watermarked video file ──────  │
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Backend** | Python, Flask |
| **Video Processing** | MoviePy (FFmpeg under the hood) |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Styling** | Custom CSS — dark theme, neon accents, glassmorphism |

---

## 📋 API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| `GET` | `/` | Serve the main page |
| `POST` | `/upload` | Accept video + watermark text, return processed filename |
| `GET` | `/download/<filename>` | Download the watermarked video |

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/Soutikkk">Soutikkk</a>
</p>
