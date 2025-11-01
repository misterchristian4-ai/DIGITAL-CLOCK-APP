# main

import tkinter as tk
# Import the classes from the other files in the same directory
from interwork import DigitalClockModel
from display import DigitalClockView
from proccessor import DigitalClockController


if __name__ == "__main__":
    # 1. Create the main Tkinter window
    root = tk.Tk()
    
    # 2. Instantiate the Model (Logic)
    model = DigitalClockModel()
    
    # 3. Instantiate the View (GUI) and place it on the window
    view = DigitalClockView(root)
    
    # 4. Instantiate the Controller, linking the Model and View, and start the loop
    controller = DigitalClockController(model, view)
    
    # 5. Start the Tkinter event loop
    root.mainloop()