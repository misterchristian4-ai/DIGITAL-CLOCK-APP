# view

import tkinter as tk

class DigitalClockView(tk.Frame):
    """Handles the UI layout and display updates."""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.root = parent
        self.root.title("MVC Digital Clock")
        self.root.geometry("400x200")
        self.root.config(bg="#222831")
        
        self.root.iconbitmap(r'C:\Users\miste\OneDrive\Desktop\TIME_CLOCK\images\clock_image.ico')

        # Center the frame within the root window
        self.grid(row=0, column=0, sticky="NSEW")
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        # Time display label
        self.time_label = tk.Label(
            self,
            font=("Consolas", 60, "bold"),
            bg="#222831",
            fg="#00ADB5"
        )
        # Initialize display to a default value
        self.time_label.config(text="00:00:00")
        self.time_label.pack(expand=True, fill='both')

    def set_time(self, current_time_string):
        """Updates the time displayed on the screen."""
        self.time_label.config(text=current_time_string)