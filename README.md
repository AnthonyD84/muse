# yt2mp3 CLI

Easy command-line tool to extract audio from a YouTube video into an MP3 file named after the video title.

## Requirements (macOS)

- Python 3.9+
- `ffmpeg`

Install ffmpeg:

```bash
brew install ffmpeg
```

## Install

One-command installer:

```bash
bash ./install.sh
```

This sets up a local virtual environment, installs the CLI, and creates:

- `~/.config/yt2mp3/config.toml`

Manual install (optional):

From this project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e .
```

## Usage

```bash
.venv/bin/yt2mp3 "https://www.youtube.com/watch?v=VIDEO_ID"
```

Optional bitrate (kbps):

```bash
.venv/bin/yt2mp3 "https://www.youtube.com/watch?v=VIDEO_ID" --quality 256
```

Optional one-off output folder override:

```bash
.venv/bin/yt2mp3 "https://www.youtube.com/watch?v=VIDEO_ID" --output-dir "~/Music/Downloads"
```

## Configuration

Default config file:

- `~/.config/yt2mp3/config.toml`

Example config:

```toml
download_folder = "~/Downloads"
```

You can also provide a custom config file per run:

```bash
.venv/bin/yt2mp3 "https://www.youtube.com/watch?v=VIDEO_ID" --config "./yt2mp3.config.toml"
```

The command prints the final MP3 path after download.
