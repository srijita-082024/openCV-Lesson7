import cv2
import numpy as np
import time


def initialize_video_capture(video_path):
    """Initialize video capture from the specified file."""
    return cv2.VideoCapture(video_path)


def capture_background(video_capture, frames=60):
    """Capture the background frame by reading the first few frames."""
    background = None
    for _ in range(frames):
        return_val, frame = video_capture.read()
        if return_val:
            background = frame
    return np.flip(background, axis=1) if background is not None else None


def create_mask(hsv_frame):
    """Create a mask for green color in the HSV frame."""
    lower_green = np.array([40, 40, 40])  # Lower bound for green
    upper_green = np.array([80, 255, 255])  # Upper bound for green
    mask = cv2.inRange(hsv_frame, lower_green, upper_green)  # Create mask for green

    mask = cv2.morphologyEx(
        mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=2
    )  # Morphological opening
    return cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=1)  # Dilation


def process_frame(frame, background):
    """Process a single frame to create the invisible effect."""
    flipped_frame = np.flip(frame, axis=1)  # Flip the frame
    hsv_frame = cv2.cvtColor(flipped_frame, cv2.COLOR_BGR2HSV)  # Convert to HSV

    mask = create_mask(hsv_frame)  # Create mask for green
    mask_inverse = cv2.bitwise_not(mask)  # Inverse the mask

    res1 = cv2.bitwise_and(background, background, mask=mask)  # Apply mask to background
    res2 = cv2.bitwise_and(flipped_frame, flipped_frame, mask=mask_inverse)  # Apply inverse mask to current frame

    return cv2.addWeighted(res1, 1, res2, 1, 0)  # Combine the results


def main(video_path):
    """Main function to run the invisible man effect."""
    raw_video = initialize_video_capture(video_path)  # Initialize video capture

    time.sleep(1)  # Allow time for the camera to warm up
    background = capture_background(raw_video)  # Capture background

    if background is None:
        print("Failed to capture background.")
        return

    while raw_video.isOpened():
        return_val, img = raw_video.read()  # Read a frame
        if not return_val:
            break

        final_output = process_frame(img, background)  # Process the frame
        cv2.imshow("INVISIBLE MAN", final_output)  # Show the output

        if cv2.waitKey(10) == 27:  # Exit on ESC key
            break

    raw_video.release()  # Release video capture
    cv2.destroyAllWindows()  # Close all OpenCV windows


if __name__ == "__main__":
    main("cat.mp4")  # Run the main function with the video file