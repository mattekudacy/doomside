# 🎮 Doom in Python

Run the classic DOOM game in Python using **PySide6** (Qt) and **cydoomgeneric**!

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![PySide6](https://img.shields.io/badge/PySide6-6.0+-green.svg)
![License](https://img.shields.io/badge/License-GPL--2.0-orange.svg)

## 📋 Requirements

- **Python 3.10+**
- **Windows/Linux/macOS**
- **C++ Build Tools** (for compiling cydoomgeneric)
  - Windows: [Visual C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
  - Linux: `sudo apt install build-essential`
  - macOS: `xcode-select --install`

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/doominpython.git
cd doominpython
```

### 2. Create a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install PySide6 cydoomgeneric numpy
```

Or using uv:

```bash
uv sync
```

### 4. Get a WAD file

You need a DOOM WAD file to play. Choose one of these options:

| Option | Description | Link |
|--------|-------------|------|
| **FreeDoom** (Recommended) | Free, open-source DOOM replacement | [Download](https://freedoom.github.io/download.html) |
| **DOOM Shareware** | Original shareware version | [doomwiki.org](https://doomwiki.org/wiki/DOOM1.WAD) |
| **Steam/GOG** | If you own DOOM | Check your game files |

Place the WAD file (e.g., `freedoom1.wad`, `DOOM1.WAD`) in the project root directory.

## 🎯 Running the Game

```bash
python doom_pyside.py
```

Or with the virtual environment:

```bash
# Windows
.venv\Scripts\python.exe doom_pyside.py

# Linux/macOS
.venv/bin/python doom_pyside.py
```

## 🎮 Controls

| Key | Action |
|-----|--------|
| `↑` / `W` | Move forward |
| `↓` / `S` | Move backward |
| `←` / `→` | Turn left/right |
| `A` / `D` | Strafe left/right |
| `Ctrl` | Fire weapon |
| `Space` | Use / Open doors |
| `Shift` | Run |
| `1` - `7` | Select weapon |
| `Enter` | Confirm / Menu select |
| `Esc` | Open menu |
| `Tab` | Show map |

## 📁 Project Structure

```
doominpython/
├── doom_pyside.py      # Main game script
├── freedoom1.wad       # WAD file (you provide this)
├── requirements.txt    # Python dependencies
├── pyproject.toml      # Project configuration
└── README.md           # This file
```

## ⚙️ How It Works

1. **cydoomgeneric** - A Cython wrapper around the [doomgeneric](https://github.com/ozkl/doomgeneric) source port that handles the DOOM engine
2. **PySide6** - Provides the window and handles keyboard input
3. **Frame rendering** - DOOM renders to a pixel buffer, which is converted to a QImage and displayed
4. **Input handling** - Qt keyboard events are translated to DOOM key codes

## 🐛 Troubleshooting

### "No WAD file found"
Place a `.wad` file in the same directory as `doom_pyside.py`

### Build errors when installing cydoomgeneric
Make sure you have C++ build tools installed:
- **Windows**: Install [Visual C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) with "Desktop development with C++"
- **Linux**: `sudo apt install build-essential python3-dev`
- **macOS**: `xcode-select --install`

### ModuleNotFoundError
Make sure your virtual environment is activated and dependencies are installed:
```bash
pip install PySide6 cydoomgeneric numpy
```

## 📜 License

This project uses code under the **GPL-2.0 License**.

- [cydoomgeneric](https://github.com/wojciech-graj/cydoomgeneric) by Wojciech Graj
- [doomgeneric](https://github.com/ozkl/doomgeneric) by ozkl
- Original DOOM by id Software

## 🙏 Credits

- **id Software** - Original DOOM game
- **[ozkl](https://github.com/ozkl)** - doomgeneric source port
- **[Wojciech Graj](https://github.com/wojciech-graj)** - cydoomgeneric Python bindings
- **[FreeDoom](https://freedoom.github.io/)** - Free WAD files

---

**Rip and tear! 🔥**
