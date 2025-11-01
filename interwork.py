# model

import time

class DigitalClockModel:
    """Handles time-related logic."""
    
    def get_current_time(self):
        """Returns current system time formatted as HH:MM:SS."""
        # time.strftime() converts the current time into a specific string format.
        return time.strftime("%H:%M:%S")