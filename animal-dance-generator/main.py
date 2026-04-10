#!/usr/bin/env python3
"""
Animal Dance Video Generator
=============================
Generates random animated-animal dancing videos via fal.ai (Kling v2.1)
and saves them with TikTok-ready captions.

Usage:
  python main.py generate              # Generate one video right now
  python main.py generate --music      # Generate + overlay random music
  python main.py schedule              # Run daily at 09:00
  python main.py schedule --time 18:30 # Run daily at 18:30
  python main.py schedule --music      # Daily + music overlay
"""

import argparse
import logging
import sys

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("generator.log"),
    ],
)
logger = logging.getLogger(__name__)


def cmd_generate(args: argparse.Namespace) -> None:
    from generator import VideoGenerator

    gen = VideoGenerator(
        model_key=args.model,
        duration=args.duration,
    )
    result = gen.generate()
    if args.music:
        result["video_path"] = gen.add_music(result["video_path"])

    print("\n" + "=" * 60)
    print(f"Video   : {result['video_path']}")
    print(f"Caption :\n{result['caption']}")
    print("=" * 60)


def cmd_schedule(args: argparse.Namespace) -> None:
    from scheduler import start

    start(
        time_str=args.time,
        add_music=args.music,
        model_key=args.model,
        duration=args.duration,
        run_now=not args.no_run_now,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate animated dancing animal TikTok videos daily."
    )
    # Shared options
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument(
        "--model",
        default="kling-v2",
        choices=["kling-v2", "kling-v1", "hailuo", "runway-gen3"],
        help="AI video model to use (default: kling-v2)",
    )
    shared.add_argument(
        "--duration",
        default="5",
        choices=["5", "10"],
        help="Video duration in seconds (default: 5)",
    )
    shared.add_argument(
        "--music",
        action="store_true",
        help="Overlay a random track from music/ onto the video",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    # generate
    sub.add_parser("generate", parents=[shared], help="Generate one video immediately")

    # schedule
    sched = sub.add_parser("schedule", parents=[shared], help="Run on a daily schedule")
    sched.add_argument(
        "--time",
        default="09:00",
        metavar="HH:MM",
        help="Time to generate daily (24h, default: 09:00)",
    )
    sched.add_argument(
        "--no-run-now",
        action="store_true",
        help="Don't generate immediately on start; wait for scheduled time",
    )

    args = parser.parse_args()

    if args.command == "generate":
        cmd_generate(args)
    elif args.command == "schedule":
        cmd_schedule(args)


if __name__ == "__main__":
    main()
