import json
import logging
import os
import random
from datetime import datetime
from pathlib import Path

import fal_client
import requests

from prompts import build_caption, build_prompt

logger = logging.getLogger(__name__)

# Available models — swap MODEL_ID to change the AI used
MODELS = {
    "kling-v2":    "fal-ai/kling-video/v2.1/standard/text-to-video",   # Best quality
    "kling-v1":    "fal-ai/kling-video/v1.6/standard/text-to-video",   # Faster / cheaper
    "hailuo":      "fal-ai/minimax/video-01",                          # Great motion
    "runway-gen3": "fal-ai/runway-gen3/turbo/text-to-video",           # Runway alternative
}

DEFAULT_MODEL = "kling-v2"


class VideoGenerator:
    def __init__(
        self,
        output_dir: str = "output",
        music_dir: str = "music",
        model_key: str = DEFAULT_MODEL,
        duration: str = "5",
    ):
        self.model = MODELS.get(model_key, MODELS[DEFAULT_MODEL])
        self.duration = duration
        self.videos_dir = Path(output_dir) / "videos"
        self.metadata_dir = Path(output_dir) / "metadata"
        self.music_dir = Path(music_dir)
        self.videos_dir.mkdir(parents=True, exist_ok=True)
        self.metadata_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def generate(self) -> dict:
        """Generate one random dancing-animal video and save it to disk."""
        prompt_data = build_prompt()

        logger.info("=" * 60)
        logger.info(f"Animal  : {prompt_data['animal']}")
        logger.info(f"Dance   : {prompt_data['dance']}")
        logger.info(f"Setting : {prompt_data['setting']}")
        logger.info(f"Style   : {prompt_data['style']}")
        logger.info(f"Model   : {self.model}")
        logger.info("=" * 60)

        video_url = self._call_api(prompt_data)
        video_path = self._download(video_url)

        caption = build_caption(prompt_data["animal"])
        metadata = {
            "timestamp": datetime.now().isoformat(),
            "filename": video_path.name,
            "model": self.model,
            "duration": self.duration,
            **{k: prompt_data[k] for k in ("prompt", "animal", "dance", "setting", "style")},
            "caption": caption,
            "video_url": video_url,
        }
        meta_path = self.metadata_dir / video_path.stem
        meta_path = meta_path.with_suffix(".json")
        meta_path.write_text(json.dumps(metadata, indent=2))

        logger.info(f"Saved   : {video_path}")
        logger.info(f"Caption :\n{caption}")

        return {
            "video_path": str(video_path),
            "metadata_path": str(meta_path),
            "caption": caption,
            **prompt_data,
        }

    def add_music(self, video_path: str) -> str:
        """Overlay a random track from the music/ folder onto the video."""
        tracks = list(self.music_dir.glob("*.mp3")) + list(self.music_dir.glob("*.wav"))
        if not tracks:
            logger.warning(
                f"No music files in '{self.music_dir}/'. "
                "Drop MP3/WAV files there to enable music overlay."
            )
            return video_path

        try:
            from moviepy.audio.fx.all import audio_loop
            from moviepy.editor import AudioFileClip, VideoFileClip
        except ImportError:
            logger.warning("moviepy not installed — skipping music. Run: pip install moviepy")
            return video_path

        track = random.choice(tracks)
        logger.info(f"Adding music: {track.name}")

        video = VideoFileClip(video_path)
        audio = AudioFileClip(str(track))

        if audio.duration < video.duration:
            audio = audio_loop(audio, duration=video.duration)
        else:
            audio = audio.subclip(0, video.duration)

        out_path = video_path.replace(".mp4", "_final.mp4")
        video.set_audio(audio).write_videofile(
            out_path, codec="libx264", audio_codec="aac", logger=None
        )
        video.close()
        audio.close()

        logger.info(f"Final video with music: {out_path}")
        return out_path

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _call_api(self, prompt_data: dict) -> str:
        """Submit generation request to fal.ai and return the video URL."""

        def _on_update(update):
            if hasattr(update, "logs"):
                for log in update.logs:
                    logger.info(f"[fal.ai] {log['message']}")

        logger.info("Submitting to fal.ai — this takes 1-3 minutes …")
        result = fal_client.subscribe(
            self.model,
            arguments={
                "prompt": prompt_data["prompt"],
                "negative_prompt": prompt_data["negative_prompt"],
                "duration": self.duration,
                "aspect_ratio": "9:16",   # Vertical — TikTok format
                "cfg_scale": 0.5,
            },
            with_logs=True,
            on_queue_update=_on_update,
        )

        # fal.ai returns {"video": {"url": "...", ...}}
        return result["video"]["url"]

    def _download(self, url: str) -> Path:
        """Download video from URL and save to the videos directory."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out = self.videos_dir / f"dance_{timestamp}.mp4"

        logger.info("Downloading video …")
        with requests.get(url, stream=True, timeout=180) as r:
            r.raise_for_status()
            with open(out, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        return out
