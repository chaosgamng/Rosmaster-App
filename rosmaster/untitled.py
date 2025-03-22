import time
from camera_rosmaster import Rosmaster_Camera
import cv2
# This is the backend library that we have to use to use the robot
from Rosmaster_Lib import Rosmaster
g_camera = Rosmaster_Camera(video_id=0x50, debug=False)
g_camera_state = 0
global g_camera_usb

# This creates a car object that will be used to control the robot
bot = Rosmaster()

# This sets up the robot to start threading the different connections to it
bot.create_receive_threading()

# set_motor( m1, m2, m3, m4) (-50 - 50) keep between these values (goes really fast)
spot = 0
bot.set_motor(spot,spot,spot,spot)
while True:
    success, frame = g_camera.get_frame()
    if success:
        print("worked")
        print(frame)
        cv2.imshow('', frame)
        if cv2.waitKey(1) == ord('q'):
            break
    bot.set_motor(spot,spot,spot,spot)
    time.sleep(0.1)
    if spot < 50:
        spot += 0.5
bot.set_motor(0,0,0,0)
