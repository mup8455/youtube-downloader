# YouTube Downloader

A simple Python program that downloads YouTube videos in their highest available resolution.

## Features

- Downloads YouTube videos in the highest available resolution.
- Automatically handles separate video and audio streams using FFmpeg.
- Saves downloaded videos to a dedicated output folder.

## Requirements

- Python 3.14+
- [Pytube](https://pytube.io/)
- [FFmpeg](https://ffmpeg.org/)

**Note:** FFmpeg must be installed separately and added to your system PATH.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/mup8455/youtube-downloader
   ```

2. Navigate into the repository:

   ```bash
   cd youtube-downloader
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Install the project dependencies:

   ```bash
   pip install .
   ```

## Usage

Run the program from the repository directory, providing a YouTube URL as a command-line argument:

```bash
python src/main.py <youtube-url>
```

Downloaded videos are saved to the `youtube-downloads` folder.

## Technologies Used

- **Python** – Main programming language.
- **Pytube** – YouTube video and stream handling.
- **FFmpeg** – Combines separate video and audio streams.

## Disclaimer

This project is intended for educational purposes. Only download content you have permission to download, and comply with YouTube's Terms of Service and applicable copyright laws.