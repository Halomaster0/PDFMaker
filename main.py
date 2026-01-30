import tkinter as tk
from PIL import Image, ImageTk, ImageGrab
import pyautogui
import pynput
import img2pdf
import os
import time
from datetime import datetime
import ctypes

try:
    # Set DPI awareness for Windows
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

class RegionSelector:
    def __init__(self):
        self.root = tk.Tk()
        self.root.attributes('-alpha', 0.3)
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.config(cursor="cross")
        
        self.canvas = tk.Canvas(self.root, cursor="cross", bg="grey")
        self.canvas.pack(fill="both", expand=True)
        
        self.start_x = None
        self.start_y = None
        self.rect = None
        self.selection = None

        self.canvas.bind("<ButtonPress-1>", self.on_button_press)
        self.canvas.bind("<B1-Motion>", self.on_move_press)
        self.canvas.bind("<ButtonRelease-1>", self.on_button_release)
        self.root.bind("<Escape>", lambda e: self.root.destroy())

    def on_button_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.rect = self.canvas.create_rectangle(self.start_x, self.start_y, 1, 1, outline='red', width=2)

    def on_move_press(self, event):
        cur_x, cur_y = (event.x, event.y)
        self.canvas.coords(self.rect, self.start_x, self.start_y, cur_x, cur_y)

    def on_button_release(self, event):
        end_x, end_y = (event.x, event.y)
        self.selection = (
            min(self.start_x, end_x),
            min(self.start_y, end_y),
            max(self.start_x, end_x),
            max(self.start_y, end_y)
        )
        self.root.destroy()

    def get_selection(self):
        self.root.mainloop()
        return self.selection

class PDFMakerApp:
    def __init__(self):
        self.region = None
        self.screenshots = []
        self.temp_dir = "temp_screenshots"
        self.running = True
        
        if not os.path.exists(self.temp_dir):
            os.makedirs(self.temp_dir)

    def select_region(self):
        print("Select the region by clicking and dragging. Press Esc to cancel.")
        selector = RegionSelector()
        self.region = selector.get_selection()
        if self.region:
            print(f"Region selected: {self.region}")
        else:
            print("No region selected. Exiting.")
            exit()

    def capture_screenshot(self):
        if not self.region:
            return
        
        # Region is (x1, y1, x2, y2)
        # pyautogui.screenshot takes (left, top, width, height)
        x1, y1, x2, y2 = self.region
        width = x2 - x1
        height = y2 - y1
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = os.path.join(self.temp_dir, f"screenshot_{timestamp}.png")
        
        # Using ImageGrab for better multi-monitor support and DPI handling
        screenshot = ImageGrab.grab(bbox=self.region)
        screenshot.save(filename)
        self.screenshots.append(filename)
        print(f"Captured screenshot {len(self.screenshots)}: {filename}")

    def finish_and_save(self):
        if not self.screenshots:
            print("No screenshots taken.")
            self.running = False
            return

        print("Compiling PDF...")
        output_filename = f"ebook_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        
        # Sort screenshots by name (which includes timestamp) to preserve order
        self.screenshots.sort()
        
        try:
            with open(output_filename, "wb") as f:
                f.write(img2pdf.convert(self.screenshots))
            print(f"Successfully created PDF: {output_filename}")
        except Exception as e:
            print(f"Error creating PDF: {e}")
        
        # Cleanup
        for f in self.screenshots:
            try:
                os.remove(f)
            except:
                pass
        try:
            os.rmdir(self.temp_dir)
        except:
            pass
            
        self.running = False

    def on_press(self, key):
        try:
            # Using 'C' for capture and 'F' for finish or whatever is convenient
            # Let's use F8 for capture and F9 for finish to avoid conflicts
            if key == pynput.keyboard.Key.f8:
                self.capture_screenshot()
            elif key == pynput.keyboard.Key.f9:
                self.finish_and_save()
                return False # Stop listener
        except AttributeError:
            pass

    def run(self):
        self.select_region()
        print("\n--- Controls ---")
        print("Press F8 to capture the selected region")
        print("Press F9 to finish and generate PDF")
        print("----------------\n")
        
        with pynput.keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()

if __name__ == "__main__":
    app = PDFMakerApp()
    app.run()
