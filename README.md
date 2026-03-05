# AM/FM Signal Modulator

A PyQt5 desktop application for visualizing **Amplitude Modulation (AM)** and **Frequency Modulation (FM)** signals in both the time and frequency domains.

---

## Features

- **AM Modulation** — visualize message, carrier, and modulated signals; includes FFT-based frequency spectrum plot
- **FM Modulation** — visualize modulator, carrier, and output signals
- **GUI** built with PyQt5, displaying results in a pop-up window
- Saves generated plots as image files to disk

---

## Project Structure

| File | Description |
|------|-------------|
| `main.py` | Core `Am` and `Fm` classes — signal generation and plotting logic |
| `ui.py` | PyQt5 GUI — input fields, buttons, and result windows |
| `Cu.ui` | Qt Designer UI layout file |
| `test.py` | Standalone FM modulation script for quick testing (no GUI) |

---

## Requirements

```
numpy
matplotlib
PyQt5
```

Install with:
```bash
pip install numpy matplotlib PyQt5
```

---

## Usage

Run the GUI application:
```bash
python ui.py
```

**AM tab inputs:**
- `MF` — Modulating frequency (Hz)
- `MA` — Modulating amplitude
- `CF` — Carrier frequency (Hz)
- `CA` — Carrier amplitude
- `S` — Number of samples (scale)
- `name` — Output filename for saved plots

**FM tab inputs** share the same fields with a separate set of controls.

Click **Draw** to generate and display the plots. Images are saved to the working directory using the provided filename.

To run the FM test script without the GUI:
```bash
python test.py
```

---

## How It Works

**AM:** The carrier signal is multiplied by `(1 + m·cos(2πf_m·t))`, where `m` is the modulation index (`MA / CA`). The frequency spectrum is computed via FFT, showing sidebands at `f_c ± f_m`.

**FM:** The instantaneous phase of the carrier is varied by the modulator, producing `sin(2πf_c·t − 2π·m·cos(2πf_m·t))`.
