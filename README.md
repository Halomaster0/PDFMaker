# PDFmaker

A simple tool to capture a specific region of your screen and compile the screenshots into a PDF. Perfect for turning e-books into PDFs.

## How to use

1.  **Run the script**:
    ```bash
    python main.py
    ```
2.  **Select Region**: 
    - A semi-transparent overlay will appear. 
    - **Click and drag** to select the area of the screen you want to capture (e.g., the e-book page).
    - Release the mouse button to confirm.
3.  **Capture Pages**:
    - Focus your e-book application.
    - Press **`F8`** every time you want to take a screenshot of the selected area.
    - You will see a confirmation message in the console for each capture.
4.  **Generate PDF**:
    - When you are finished, press **`F9`**.
    - The tool will compile all captured images into a PDF file named `ebook_YYYYMMDD_HHMMSS.pdf` in the same directory.
    - Temporary images will be deleted automatically.

## Requirements

- Python 3.x
- Dependencies (installed via `pip install -r requirements.txt`)
