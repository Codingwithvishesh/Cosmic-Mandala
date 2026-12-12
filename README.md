# Cosmic Mandala

A cosmic mandala coded in pure Python. Petals, stars and lace draw themselves ring by ring.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + math

## Setup
```bash
pip install pillow numpy imageio imageio-ffmpeg
```

## Run
```bash
python main.py
```

## Video (auto-saved)
When the run finishes, a vertical 1080x1920 (9:16) video named **cosmic_mandala.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
The footer "made with ❤️ codingwithvishesh" is already added at the bottom of the video.
The run takes about half a minute. A turtle window opens and you can watch the mandala being drawn.

## How it works
Python draws it ring by ring: a center star, four rings of leaf-shaped petals that turn from gold to pink to violet, a star polygon, a lace of 36 overlapping circles and a glowing outer ring with 12 jewels.

## Settings (top of main.py)
- `STEP`: points drawn before the screen refreshes (smaller = slower drawing)
- `STOPS`: the 4 colors of the gradient, `BG`: background color
- `RINGS`: number of petals, size and layers of every ring
- `recorder.start(...)`: `every` = video speed (bigger = shorter video), `zoom` = size of the mandala

## Follow
Instagram: @codingwithvishesh
