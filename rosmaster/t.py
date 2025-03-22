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
import threading
import matplotlib.pyplot as plt
# This is the backend library that we have to use to use the robot
from Rosmaster_Lib import Rosmaster
g_camera = Rosmaster_Camera(video_id=0x50, debug=False)
g_camera_state = 0
global g_camera_usb


# Load dataset
class ImageDataset(Dataset):
	def __init__(self, csv_path, transform=None):
		self.data = pd.read_csv(csv_path, nrows = 10000)
		self.transform = transform
		self.label_mapping = {label: idx for idx, label in enumerate(self.data['Label'].unique())}

	def __len__(self):
		return len(self.data)

	def __getitem__(self, idx):
		img_path = self.data.iloc[idx]['Files']
		label = self.label_mapping[self.data.iloc[idx]['Label']]
		image = Image.open(img_path).convert('RGB')

		if self.transform:
			image = self.transform(image)

		return image, label
# Transformations
transform = transforms.Compose([
        transforms.Resize((128, 128)),
        transforms.ToTensor(),
]

)

dataset = ImageDataset('data.csv', transform=transform)
dataset.label_mapping


# Define CNN model
class CNN(nn.Module):
	def __init__(self, num_classes):
		super(CNN, self).__init__()
		self.conv1 = nn.Conv2d(3, 32, kernel_size=3, padding=1)
		self.pool = nn.MaxPool2d(2, 2)
		self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
		self.fc1 = nn.Linear(64 * 32 * 32, 128)
		self.fc2 = nn.Linear(128, num_classes)
		self.relu = nn.ReLU()

	def forward(self, x):
		x = self.pool(self.relu(self.conv1(x)))
		x = self.pool(self.relu(self.conv2(x)))
		x = x.view(x.shape[0], -1)
		x = self.relu(self.fc1(x))
		x = self.fc2(x)
		return x


model = CNN(3)  # Ensure num_classes matches training
model.load_state_dict(torch.load("cnn_model.pth", map_location=torch.device('cpu')))
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)
model.eval()  # Set model to evaluation mode

def predict_image(image, model, transform, label_mapping):
	# Load and display the image
        image = Image.fromarray(image)
	# Transform and prepare for prediction
        model.eval()
        image = transform(image).unsqueeze(0).to(device)  # Add batch dimension

        with torch.no_grad():
            output = model(image)
            _, predicted = torch.max(output, 1)

        label = {v: k for k, v in label_mapping.items()}[predicted.item()]
        return label


class CountdownThread(threading.Thread):
    def __init__(self, counter):
        threading.Thread.__init__(self)
        self.counter = counter
        self.running = True

    def run(self):
        while self.counter > 0 and self.running:
            print(f"Time remaining: {self.counter} seconds")
            self.counter -= 1
            time.sleep(1)
        self.running = False

# This creates a car object that will be used to control the robot
bot = Rosmaster()

# This sets up the robot to start threading the different connections to it
bot.create_receive_threading()

# set_motor( m1, m2, m3, m4) (-50 - 50) keep between these values (goes really fast)
spot = 0
bot.set_motor(spot,spot,spot,spot)

countdown_timer = CountdownThread(0)
countdown_timer.start()
total_frames = []
timers = False
out = cv2.VideoWriter("output.mp4", cv2.VideoWriter_fourcc(*'mp4v'), 30, (480, 640))
while spot <= 100:
    success, frame = g_camera.get_frame()
    total_frames.append(frame)
    # image_path = 'test.png'
    if success:
        out.write(frame)
        predicted_label = predict_image(frame, model, transform, dataset.label_mapping)
        print(timers,predicted_label)

        print(frame.shape)

        if countdown_timer.running == False:
            timers = False
        else:
            timers = True

        if timers == False: 
            if predicted_label == 'rectangle':
            # set the throttle to like 75%
                print('Fast')
                bot.set_motor(30,30,30,30)
                countdown_timer = CountdownThread(5)
                countdown_timer.start()
            if predicted_label == 'triangle':
                bot.set_motor(0,0,0,0)
        cv2.imshow('', frame)
        if cv2.waitKey(1) == ord('q'):
            break
    time.sleep(0.1)
bot.set_motor(0,0,0,0)

out.release()


