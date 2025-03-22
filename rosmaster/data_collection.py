import numpy as np
import cv2
from Rosmaster_Lib import Rosmaster
from camera_rosmaster import Rosmaster_Camera
import time
g_camera = Rosmaster_Camera(video_id=0x50, debug=False)

num = 1

filepath = './images/'
robot = Rosmaster()
while(True):
    success, frame = g_camera.get_frame()
    if success:
        # arr = np.asarray(frame)
        values = robot.get_motion_data()
        cv2.imwrite(filepath + 'image-' + str(num) + '_' + str(values[0]) + '_' + str(values[1]) + '_' + str(values[2]) + '.png', frame)
        num+=1
        time.sleep(1)

