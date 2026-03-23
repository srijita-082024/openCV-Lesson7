import cv2
import numpy as np

# Load the video
cap = cv2.VideoCapture('cat.mp4')  # Replace with your video file path

# Read the first frame to get the background
ret, background = cap.read()
if not ret:
    print("Failed to read video")
    cap.release()
    exit()

# Convert the background to HSV color space
background_hsv = cv2.cvtColor(background, cv2.COLOR_BGR2HSV)

# Define the color range for masking (e.g., green)
lower_color = np.array([35, 100, 100])  # Lower bound for green color in HSV
upper_color = np.array([85, 255, 255])  # Upper bound for green color in HSV

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert the current frame to HSV color space
    frame_hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Create a mask for the specified color
    mask = cv2.inRange(frame_hsv, lower_color, upper_color)

    # Invert the mask to get the background
    mask_inv = cv2.bitwise_not(mask)

    # Use the mask to extract the background and the foreground
    background_part = cv2.bitwise_and(background, background, mask=mask)
    foreground_part = cv2.bitwise_and(frame, frame, mask=mask_inv)

    # Combine the background and foreground
    result = cv2.add(background_part, foreground_part)

    # Display the result
    cv2.imshow('Invisibility Cloak Effect', result)

    # Break the loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video capture object and close all windows
cap.release()
cv2.destroyAllWindows()