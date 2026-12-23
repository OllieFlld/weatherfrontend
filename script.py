import os

from PIL import Image
import requests
from io import BytesIO

import gpiod
import gpiodevice
from gpiod.line import Bias, Direction, Edge

from inky import InkyE673
display = InkyE673()

# Setup Buttons
SW_A = 5
SW_B = 6
SW_C = 16  # Set this value to '25' if you're using a Impression 13.3"
SW_D = 24

BUTTONS = [SW_A, SW_B, SW_C, SW_D]
# These correspond to buttons A, B, C and D respectively
LABELS = ["A", "B", "C", "D"]

INPUT = gpiod.LineSettings(direction=Direction.INPUT, bias=Bias.PULL_UP, edge_detection=Edge.FALLING)
chip = gpiodevice.find_chip_by_platform()
OFFSETS = [chip.line_offset_from_id(id) for id in BUTTONS]
line_config = dict.fromkeys(OFFSETS, INPUT)
request = chip.request_lines(consumer="spectra6-buttons", config=line_config)


backendurl = os.environ['BACKEND_URL']


def handle_button(event):
    index = OFFSETS.index(event.line_offset)
    gpio_number = BUTTONS[index]
    label = LABELS[index]
    print(f"Button press detected on GPIO #{gpio_number} label: {label}")


    if gpio_number == SW_A:
        # next image
        result = requests.get(backendurl + '/refresh')
        img = Image.open(BytesIO(result.content))
    if gpio_number == SW_B:
        result = requests.get(backendurl + '/refresh')
        img = Image.open(BytesIO(result.content))
    if gpio_number == SW_C:
        result = requests.get(backendurl + '/refresh')
        img = Image.open(BytesIO(result.content))
    if gpio_number == SW_D:
        result = requests.get(backendurl + '/refresh')
        img = Image.open(BytesIO(result.content))
    display.set_image(img)

    display.show()

while True:
    for event in request.read_edge_events():
        handle_button(event)

result = requests.get(backendurl + '/refresh')
img = Image.open(BytesIO(result.content))
display.set_image(img)


display.show()