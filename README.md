
# V-Speeds Training Video Generator

This project generates a **2-minute MP4 training video (720p)** explaining aviation **V-speeds** with:
- Split screen (Airplane phases on left, Airspeed Indicator on right)
- Moving ASI needle with callouts for V-speeds (V_SO, V_FE, V_S1, V_NO, V_A, V_NE)
- Intro/Outro slides ("Created by Ashutosh Nanaware")

## How it works
- `main.py` generates frames and builds the video with **Matplotlib** + **MoviePy**.
- GitHub Actions can auto-render the MP4 when you push this repo.

## Output
- **vspeeds_training.mp4** (2 min, 720p, clean training style)
- Conceptual, step-by-step, for aviation analysts.

## Run Locally
```bash
pip install -r requirements.txt
python main.py
```
