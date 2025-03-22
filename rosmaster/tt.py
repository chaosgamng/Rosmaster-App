import time
from camera_rosmaster import Rosmaster_Camera
import cv2
import torch
import torch.nn as nn
import torch.optim as optim
import torchvision.transforms as transforms
from torch.utils.data import Dataset, DataLoader
from PIL import Image
import pandas as pd
import os
import matplotlib.pyplot as plt
# This is the backend library that we have to use to use the robot
from Rosmaster_Lib import Rosmaster
from ultralytics import YOLO
import numpy as np
model = YOLO('./dev/best.pt')

bot = Rosmaster()
g_camera = Rosmaster_Camera(video_id=0x50, debug=False)
g_camera_state = 0
global g_camera_usb


# This sets up the robot to start threading the different connections to it
bot.create_receive_threading()
scale = 640.0
# set_motor( m1, m2, m3, m4) (-50 - 50) keep between these values (goes really fast)
while True:
    success, frame = g_camera.get_frame()
    if success:

        results = model(frame)

        turn_ratio = 0.0

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                class_id = int(box.cls[0])
                class_name = result.names[class_id]
                confidence = float(box.conf[0])
                turn_ratio = (x1 / scale)
                print(x1, scale, turn_ratio)
                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

                # Add label and confidence
                label = f"{class_name}: {confidence:.2f}"
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

        # cv2.imshow('', frame)
        if cv2.waitKey(1) == ord('q'):
            break
        
        if results:

            if turn_ratio < 0.5 and turn_ratio > 0.01:
                bot.set_motor(30 - (20 * (1 - turn_ratio)),20 - (20 * (1 - turn_ratio)), 30 + (20 * (1 - turn_ratio)), 30 + (20 * (1 - turn_ratio)))
            elif turn_ratio > 0.5:
                bot.set_motor(30 + (20 * (1 - turn_ratio)),30 + (20 * (1 - turn_ratio)), 30 - (20 * (1 - turn_ratio)), 30 - (20 * (1 - turn_ratio)))
            elif turn_ratio == 0.5:
                bot.set_motor(20,20,20,20)        
            else:
                bot.set_motor(0,0,0,0)

bot.set_motor(0,0,0,0)


