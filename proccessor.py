# controller

class DigitalClockController:
    """Manages the connection and communication between Model and View."""
    
    def __init__(self, model, view):
        self.model = model
        self.view = view
        
        # Start the clock update loop immediately
        self.update_clock()

    def update_clock(self):
        """
        Fetches the time from the Model and tells the View to update the display.
        Then schedules the next update.
        """
        # 1. Ask the Model for the data (current time)
        current_time = self.model.get_current_time()
        
        # 2. Tell the View to update its display with the new data
        self.view.set_time(current_time)
        
        # 3. Schedule this function to run again in 1000 milliseconds (1 second)
        self.view.root.after(1000, self.update_clock)