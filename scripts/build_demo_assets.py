#!/usr/bin/env python3
"""Capture the real CLI demo as terminal-style PNGs and a short GIF."""
from __future__ import annotations
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / "assets" / "demo"
OUT.mkdir(parents=True, exist_ok=True)
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT = ImageFont.truetype(FONT_PATH, 24)
SMALL = ImageFont.truetype(FONT_PATH, 20)


def run(args: list[str], root: Path) -> str:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(PROJECT / "src")
    result = subprocess.run(args, cwd=PROJECT, env=env, text=True, capture_output=True, check=True)
    return result.stdout.strip()


def terminal_frame(title: str, command: str, output: str) -> Image.Image:
    lines = [f"$ {command}"] + output.splitlines()
    width = 1400
    height = max(360, 110 + 32 * len(lines))
    image = Image.new("RGB", (width, height), "#0b1020")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, width, 64), fill="#171e35")
    draw.ellipse((24, 25, 38, 39), fill="#ff6b6b")
    draw.ellipse((48, 25, 62, 39), fill="#ffd166")
    draw.ellipse((72, 25, 86, 39), fill="#5eead4")
    draw.text((112, 20), title, font=SMALL, fill="#d8dff5")
    y = 90
    for i, line in enumerate(lines):
        if len(line) > 110:
            line = line[:107] + "..."
        draw.text((32, y), line, font=FONT, fill="#f2f5ff" if i == 0 else "#b9c6e4")
        y += 32
    return image


with tempfile.TemporaryDirectory(prefix="muse-readme-demo-") as temp:
    root = Path(temp)
    init = run(["python3", "-m", "muse_glasses.cli", "init", "--root", str(root)], root)
    shutil.copy2(PROJECT / "support/assets/muse-capture-comic.png", root / "inbox" / "capture.jpg")
    scan = run(["python3", "-m", "muse_glasses.cli", "scan", "--root", str(root / "inbox")], root)
    process = run(["python3", "-m", "muse_glasses.cli", "process", "--root", str(root), "--dry-run"], root)
    frames = [
        terminal_frame("Muse AI Glasses · initialize", "python -m muse_glasses.cli init --root ./runtime", init),
        terminal_frame("Muse AI Glasses · inspect inbox", "python -m muse_glasses.cli scan --root ./runtime/inbox", scan),
        terminal_frame("Muse AI Glasses · safe curation preview", "python -m muse_glasses.cli process --root ./runtime --dry-run", process),
    ]
    names = ["01-init.png", "02-scan.png", "03-dry-run.png"]
    for name, frame in zip(names, frames): frame.save(OUT / name)
    frames[0].save(OUT / "demo.gif", save_all=True, append_images=frames[1:], duration=1100, loop=0, optimize=False)
print(f"Wrote {len(names)} screenshots and {OUT / 'demo.gif'}")
