import time
from rosmaster.camera_rosmaster import Rosmaster_Camera
import cv2
import torch
import torchvision as tv
import torchvision.transforms as transforms
import pandas as pd
# This is the backend library that we have to use to use the robot
from Rosmaster_Lib import Rosmaster
import numpy as np

class car_model(torch.nn.Module):
    def __init__(self):
        super(car_model, self).__init__()

        self.conv = torch.nn.Sequential(
            torch.nn.Conv2d(3, 64, (3,3), 1, 1),
            torch.nn.MaxPool2d((2,2), 2, 1),
            torch.nn.LeakyReLU(),

            torch.nn.Conv2d(64, 128, (3,3), 1, 1),
            torch.nn.MaxPool2d((2,2), 2, 1),
            torch.nn.LeakyReLU(),

            torch.nn.Conv2d(128, 256, (3,3), 1, 1),
            torch.nn.MaxPool2d((2,2), 2, 1),
            torch.nn.LeakyReLU(),

            torch.nn.Conv2d(256, 512, (3,3), 1, 1),
            torch.nn.LeakyReLU(),
        )

        self.lin = torch.nn.Sequential(
            torch.nn.Linear(557568, 256),
            torch.nn.LeakyReLU(),
            torch.nn.Linear(256, 2),
        )

        

    def forward(self, image, **kwargs):
        x = self.conv(image)
        x = torch.flatten(x, start_dim=1) 
        x = self.lin(x)
        return x


bot = Rosmaster()
g_camera = Rosmaster_Camera(video_id=0x50, debug=False)
g_camera_state = 0
global g_camera_usb


# This sets up the robot to start threading the different connections to it
bot.create_receive_threading()
model = car_model()

model.load_state_dict(torch.load('/home/jetson/Rosmaster-App/baseline.pt', map_location=torch.device('cpu')))
radius = 30 
color = (0, 255, 0)

while True:
    success, img = g_camera.get_frame()
    # cv2.imwrite("img.png", img)
    frame = img
    
    if success:
        # img = tv.io.read_image('img.png')
        lower_green = np.array([0, 0, 0])   # hue, saturation, value
        upper_green = np.array([255, 200, 255])
        green_mask = cv2.inRange(img, lower_green, upper_green)

        floor_start = int(green_mask.shape[0]*0.5)

        green_mask[:floor_start, :] = 255


        mask_inv = cv2.bitwise_not(green_mask)
        tape_area = cv2.bitwise_and(img, img, mask=mask_inv)

        img = transforms.ToTensor()(tape_area)
        img = transforms.Resize((int(256),int(256)))(img)
        img = img.unsqueeze(dim = 0)

        results = model(img)
        
        move = results[0].detach()

        # turn_ratio = move[0]

        print(move)

        # # Define the center of the circle (x, y) and the radius
        # center_coordinates = (int(move[0] * 640), int(move[1] * 480))  # Example coordinates


        # if turn_ratio < 0.5 and turn_ratio > 0.00001:
        #     bot.set_motor(30 - (30 * (1 - turn_ratio)),30 - (30 * (1 - turn_ratio)), 30 + (30 * (1 - turn_ratio)), 30 + (30 * (1 - turn_ratio)))
        # elif turn_ratio > 0.5:
        #     bot.set_motor(30 + (30 * (1 - turn_ratio)),30 + (30 * (1 - turn_ratio)), 30 - (30 * (1 - turn_ratio)), 30 - (30 * (1 - turn_ratio)))
        # elif turn_ratio == 0.5:
        #     bot.set_motor(20,20,20,20)        
        # else:
        #     bot.set_motor(0,0,0,0)

        # cv2.circle(frame, center_coordinates, radius, color, -1)
        bot.set_car_motion(move[0], 0, move[1])

        # cv2.imshow('', frame)
        if cv2.waitKey(1) == ord('q'):
            break


bot.set_car_motion(0,0,0)


