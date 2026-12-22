# Image Editing Platform (OpenCV + Tkinter)

A desktop photo editor, video editor and collage maker written in Python with OpenCV, Pillow and Tkinter. It was built as a project for the "Programming for Artificial Intelligence" course (AIL-201) at Bahria University Karachi.

## Features

**Photo editor (`final.py`)**
- Open and save images, undo / redo.
- Sliders for brightness, contrast, sharpness and colour.
- Filters: blur, emboss, edge enhance, vignette, grayscale, sepia, sketch, watercolor-style contours, pastel, polaroid, sparkle, noise reduction.
- Resize (resize, thumbnail, aspect ratio), crop with the mouse, rotate, flip, free-hand drawing.
- Live plot (Matplotlib) embedded in the window.

**Video editor (`Videoeditor.py`)**
- Open a video, play / pause / restart, rotate.
- Frame filters: grayscale, sepia, blur, Canny edges, with undo / redo.
- Add an MP3 as background music (MoviePy).

**Collage maker (`Compile.py`)**
- Add several images and arrange them in a grid or horizontal layout.
- Launcher window that leads to the collage maker.

## How it works

Each tool is a stand-alone Tkinter script. Images are held as Pillow / NumPy arrays, filters are applied with OpenCV, Pillow (`ImageFilter`, `ImageEnhance`) or NumPy, and an undo / redo stack (`deque`) keeps earlier states. The video editor reads frames with `cv2.VideoCapture`, filters them frame by frame and shows them in a Tkinter label.

## Tech stack

Python, Tkinter, OpenCV, Pillow, NumPy, Matplotlib, MoviePy.

## Setup & run

```bash
pip install opencv-python pillow numpy matplotlib "moviepy<2"
python final.py        # photo editor
```

`Videoeditor.py` and `Compile.py` load a background image (`Pict.jpg` / `Picture2.jpg`) from an absolute Windows path of the original author's machine, and currently contain a stray double quote in that `Image.open(""C:\...")` call, so they will not start until the path is fixed (for example `Image.open("Pict.jpg")`). `Picture2.jpg` is not included in the repository. In the launcher screen of `Compile.py`, only the COLLAGE button is connected.

## Project structure

```
final.py                      Photo editor
Videoeditor.py                Video editor
Compile.py                    Launcher and collage maker
test.py                       Small Pillow transparency experiment
Pict.jpg                      Background image
PAI LAB REPORT.docx           Course project report
```
