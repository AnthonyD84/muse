from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore[import-not-found]

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


def get_downloads_dir() -> Path:
    return Path.home() / "Downloads"


def get_default_config_path() -> Path:
    return Path.home() / ".config" / "yt2mp3" / "config.toml"


def load_download_dir(config_path: Path) -> Path:
    if not config_path.exists():
        return get_downloads_dir()

    with config_path.open("rb") as file_handle:
        config_data = tomllib.load(file_handle)

    configured_path = config_data.get("download_folder")
    if not configured_path:
        return get_downloads_dir()

    return Path(configured_path).expanduser()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="yt2mp3",
        description="Download audio from a YouTube link as MP3.",
    )
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "--quality",
        default="192",
        help="MP3 bitrate in kbps (default: 192)",
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Output folder (overrides config/default)",
    )
    parser.add_argument(
        "--config",
        default=str(get_default_config_path()),
        help="Path to config TOML file (default: ~/.config/yt2mp3/config.toml)",
    )
    return parser.parse_args()


def download_mp3(url: str, quality: str, output_dir: Path) -> Path:
    downloads_dir = output_dir
    downloads_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "noplaylist": True,
        "outtmpl": str(downloads_dir / "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality,
            }
        ],
    }

    with YoutubeDL(ydl_opts) as downloader:
        info = downloader.extract_info(url, download=False)
        expected_path = Path(downloader.prepare_filename(info)).with_suffix(".mp3")
        downloader.download([url])

    return expected_path


def main() -> int:
    args = parse_args()
    config_path = Path(args.config).expanduser()

    if args.output_dir:
        output_dir = Path(args.output_dir).expanduser()
    else:
        output_dir = load_download_dir(config_path)

    try:
        output_path = download_mp3(args.url, args.quality, output_dir)
    except DownloadError as error:
        print(f"Error: could not download audio. {error}", file=sys.stderr)
        print("Tip: make sure ffmpeg is installed (e.g. brew install ffmpeg).", file=sys.stderr)
        return 1
    except Exception as error:  # noqa: BLE001
        print(f"Unexpected error: {error}", file=sys.stderr)
        return 1

    print(f"Saved MP3 to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
