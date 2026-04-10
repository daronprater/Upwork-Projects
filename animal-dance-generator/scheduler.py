import logging
import time

import schedule

from generator import VideoGenerator

logger = logging.getLogger(__name__)


def _run_job(generator: VideoGenerator, add_music: bool) -> None:
    logger.info("Starting scheduled video generation …")
    try:
        result = generator.generate()
        if add_music:
            result["video_path"] = generator.add_music(result["video_path"])
        logger.info(f"Done! Video: {result['video_path']}")
    except Exception as exc:
        logger.error(f"Generation failed: {exc}", exc_info=True)


def start(
    time_str: str = "09:00",
    add_music: bool = False,
    model_key: str = "kling-v2",
    duration: str = "5",
    run_now: bool = True,
) -> None:
    """Block the process and generate one video every day at `time_str`."""
    generator = VideoGenerator(model_key=model_key, duration=duration)

    logger.info(f"Scheduler started — generating daily at {time_str}")
    schedule.every().day.at(time_str).do(_run_job, generator=generator, add_music=add_music)

    if run_now:
        logger.info("Generating first video immediately …")
        _run_job(generator, add_music)

    while True:
        schedule.run_pending()
        time.sleep(30)
