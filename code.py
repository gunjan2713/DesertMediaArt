code.py
import time
import board
import neopixel

# Setting up the NeoPixel
pixel = neopixel.NeoPixel(board.NEOPIXEL, 1, brightness=0.5, auto_write=False)

# defining the colors for day cycle
NIGHT = (0, 0, 50)       
DAWN = (128, 0, 128)     
SUNRISE = (255, 128, 0)  
NOON = (255, 255, 255)   
SUNSET = (255, 64, 0)    
TWILIGHT = (0, 0, 30)    

# function to fade smoothly from one color to another
def fade_color(start, end, steps=50, delay=0.05):
  #  fade the pixel from start color to end color. steps is how many steps in the fade. delay is how long to wait between steps
    for i in range(steps):
        # calculate the current color by mixing start and end colors
        r = int(start[0] + (end[0] - start[0]) * i / steps)
        g = int(start[1] + (end[1] - start[1]) * i / steps)
        b = int(start[2] + (end[2] - start[2]) * i / steps)
        
        # update the pixel color
        pixel[0] = (r, g, b)
        pixel.show()
        time.sleep(delay)

# record the start time
start_time = time.time()
duration = 30  

# Main loop-> go through the day-night cycle fro 30 seconds
while time.time() - start_time < duration:
    fade_color(NIGHT, DAWN)      
    fade_color(DAWN, SUNRISE)   
    fade_color(SUNRISE, NOON)   
    time.sleep(1)                
    fade_color(NOON, SUNSET)    
    fade_color(SUNSET, TWILIGHT) 
    fade_color(TWILIGHT, NIGHT) 

# turn off the pixel after finishing
pixel[0] = (0, 0, 0)
pixel.show()