"""
Doom in Python using PySide6 and cydoomgeneric
Place your WAD file (e.g., DOOM1.WAD, freedoom1.wad) in the same directory as this script.
"""

import sys
import threading
from pathlib import Path
from typing import Optional

from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget
from PySide6.QtGui import QImage, QPixmap, QKeyEvent
from PySide6.QtCore import Qt, Signal, QObject, QTimer
import cydoomgeneric as cdg
import numpy as np

# Doom screen dimensions
DOOM_WIDTH = 640
DOOM_HEIGHT = 400
SCALE_FACTOR = 2  # Scale up for better visibility

# Global reference to the window (needed for callbacks)
doom_window = None


class FrameSignal(QObject):
    frame_ready = Signal(np.ndarray)


def get_qt_to_doom_keys():
    return {
        Qt.Key_Left: cdg.Keys.LEFTARROW,
        Qt.Key_Right: cdg.Keys.RIGHTARROW,
        Qt.Key_Up: cdg.Keys.UPARROW,
        Qt.Key_Down: cdg.Keys.DOWNARROW,
        Qt.Key_Control: cdg.Keys.FIRE,
        Qt.Key_Space: cdg.Keys.USE,
        Qt.Key_Shift: cdg.Keys.RSHIFT,
        Qt.Key_Escape: cdg.Keys.ESCAPE,
        Qt.Key_Return: cdg.Keys.ENTER,
        Qt.Key_Tab: cdg.Keys.TAB,
        Qt.Key_1: ord('1'),
        Qt.Key_2: ord('2'),
        Qt.Key_3: ord('3'),
        Qt.Key_4: ord('4'),
        Qt.Key_5: ord('5'),
        Qt.Key_6: ord('6'),
        Qt.Key_7: ord('7'),
        Qt.Key_W: cdg.Keys.UPARROW,
        Qt.Key_A: cdg.Keys.STRAFE_L,
        Qt.Key_S: cdg.Keys.DOWNARROW,
        Qt.Key_D: cdg.Keys.STRAFE_R,
        Qt.Key_Y: ord('y'),
        Qt.Key_N: ord('n'),
    }


# Callback functions for cydoomgeneric
def draw_frame(pixels: np.ndarray) -> None:
    global doom_window
    if doom_window:
        doom_window.frame_signal.frame_ready.emit(pixels.copy())


def get_key() -> Optional[tuple]:
    global doom_window
    if doom_window and doom_window.key_queue:
        return doom_window.key_queue.pop(0)
    return None


def set_window_title(title: str) -> None:
    global doom_window
    if doom_window:
        doom_window.setWindowTitle(f"Doom - {title}")


class DoomWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Doom - PySide6")
        self.setFixedSize(DOOM_WIDTH * SCALE_FACTOR, DOOM_HEIGHT * SCALE_FACTOR)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)

        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setScaledContents(True)
        layout.addWidget(self.image_label)

        self.key_queue = []
        self.qt_to_doom_keys = get_qt_to_doom_keys()

        self.frame_signal = FrameSignal()
        self.frame_signal.frame_ready.connect(self.update_frame)

        self.doom_thread = None

    def find_wad_file(self):
        script_dir = Path(__file__).parent
        wad_patterns = ["*.wad", "*.WAD"]

        for pattern in wad_patterns:
            wad_files = list(script_dir.glob(pattern))
            if wad_files:
                return wad_files[0]

        return None

    def start_doom(self):
        wad_file = self.find_wad_file()
        if not wad_file:
            sys.exit(1)

        self.doom_thread = threading.Thread(target=self.run_doom, args=(str(wad_file),), daemon=True)
        self.doom_thread.start()

    def run_doom(self, wad_path: str):
        try:
            cdg.init(
                DOOM_WIDTH,
                DOOM_HEIGHT,
                draw_frame,
                get_key,
                set_window_title=set_window_title
            )
            cdg.main(argv=['doom', '-iwad', wad_path])
        except Exception as e:
            print(f"Doom error: {e}")

    def update_frame(self, pixels: np.ndarray):
        try:
            image = QImage(
                pixels.tobytes(),
                DOOM_WIDTH,
                DOOM_HEIGHT,
                DOOM_WIDTH * 4,
                QImage.Format_RGB32
            )

            scaled_image = image.scaled(
                DOOM_WIDTH * SCALE_FACTOR,
                DOOM_HEIGHT * SCALE_FACTOR,
                Qt.KeepAspectRatio,
                Qt.FastTransformation
            )

            self.image_label.setPixmap(QPixmap.fromImage(scaled_image))
            QApplication.processEvents()

        except Exception as e:
            print(f"Error drawing frame: {e}")

    def keyPressEvent(self, event: QKeyEvent):
        if event.isAutoRepeat():
            return

        key = event.key()
        if key in self.qt_to_doom_keys:
            doom_key = self.qt_to_doom_keys[key]
            self.key_queue.append((1, doom_key))  # 1 = pressed

    def keyReleaseEvent(self, event: QKeyEvent):
        if event.isAutoRepeat():
            return

        key = event.key()
        if key in self.qt_to_doom_keys:
            doom_key = self.qt_to_doom_keys[key]
            self.key_queue.append((0, doom_key))  # 0 = released

    def closeEvent(self, event):
        event.accept()
        sys.exit(0)


def main():
    global doom_window

    app = QApplication(sys.argv)

    doom_window = DoomWindow()
    doom_window.show()

    QTimer.singleShot(100, doom_window.start_doom)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
