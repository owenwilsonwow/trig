# TrigExplorer

Interactive trigonometry toolkit — an animated web visualiser and a Python CLI/library.

---

## Web visualiser

Open `index.html` in any browser (no build step needed).

| Tab | What it does |
|-----|-------------|
| **Unit Circle** | Move the mouse to explore sin, cos, and tan live on the unit circle |
| **Wave Plotter** | Adjust amplitude, frequency, and phase of two sine waves and see their sum |
| **Fourier Series** | Drag the terms slider to watch a Fourier series converge to square, sawtooth, or triangle waves |

---

## Python package

### Install

```bash
pip install -e .          # development install (editable)
# or
pip install -r requirements.txt  # just the dependencies
```

Requires Python 3.10+ and NumPy / Matplotlib.

### CLI usage

```bash
# Compute all six trig functions
trig compute 0.785398         # in radians
trig compute 45 --degrees     # in degrees

# Verify identities
trig identity 30              # angle in degrees

# Static unit circle plot
trig circle 60                # 60°

# Animated unit circle
trig animate
trig animate --interval 15    # faster animation

# Fourier series
trig fourier                  # square wave, 10 terms
trig fourier --terms 20 --wave sawtooth
trig fourier --terms 15 --wave triangle

# Lissajous figure
trig lissajous --a 3 --b 2 --delta 45

# 3-D trig helix
trig 3d
```

### Library usage

```python
from trig_explorer import core, visualize

# Core math
v = core.from_degrees(45)
print(v)
# Angle: 45.0000°  (0.785398 rad)
#   sin = 0.707107    csc = 1.414214
#   cos = 0.707107    sec = 1.414214
#   tan = 1.000000    cot = 1.000000

print(core.quadrant(2.5))           # 2
print(core.reference_angle(2.5))    # reference angle in radians

ids = core.verify_identities(1.2)   # dict of {identity: bool}

# Visualisations
visualize.plot_unit_circle(angle_deg=60)
visualize.animate_unit_circle(interval=20)
visualize.plot_fourier_series(n_terms=15, waveform='sawtooth')
visualize.plot_lissajous(a=5, b=4, delta_deg=90)
visualize.plot_3d_helix()
```

---

## Project layout

```
trig/
├── index.html          # Web visualiser entry point
├── trig.js             # Web visualiser JavaScript
├── trig_explorer/      # Python package
│   ├── __init__.py
│   ├── core.py         # Pure math: six trig functions, identities, quadrants
│   ├── visualize.py    # Matplotlib plots and animations
│   └── cli.py          # `trig` command-line interface
├── trig.py             # Legacy 2-D animation script
├── 3dtrig.py           # Legacy 3-D surface script
├── requirements.txt
└── pyproject.toml
```

---

## License

MIT
