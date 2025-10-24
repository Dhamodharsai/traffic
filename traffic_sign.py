import os
import random
from PIL import Image  # PIL is included in many distributions like Python 3.9 on Windows

# Basic "fake" model simulation
def recognize_sign(image_path):
    filename = os.path.basename(image_path).lower()

    if "stop" in filename:
        return "Stop Sign"
    elif "yield" in filename:
        return "Yield Sign"
    elif "speed" in filename:
        return "Speed Limit Sign"
    elif "noentry" in filename or "no_entry" in filename:
        return "No Entry Sign"
    elif "priority" in filename:
        return "Priority Over Oncoming Traffic"
    elif "nopeds" in filename or "no_pedestrian" in filename:
        return "No Pedestrian Crossing"
    elif "nouturn" in filename or "no_uturn" in filename:
        return "No U-turn"
    else:
        return "Unknown Sign"


# Load and show image (optional visualization)
def display_image(image_path):
    try:
        img = Image.open(image_path)
        img.show()  # This will open the default image viewer to display the image
    except Exception as e:
        print("Error opening image:", e)

# Main code
def main():
    print("==== Traffic Sign Recognizer ====")

    # Get the current folder where the script is located
    folder_path = os.path.dirname(os.path.realpath(__file__))

    # List all files in the folder
    files = os.listdir(folder_path)

    # Filter out the image files
    image_files = [file for file in files if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif'))]

    # If no image files are found, return
    if not image_files:
        print("❌ No image files found in the folder.")
        return

    # Pick a random image file from the list
    random_image = random.choice(image_files)
    print(f"Picked image: {random_image}")

    # Get the full path of the selected image
    image_path = os.path.join(folder_path, random_image)

    # Get label for the image
    label = recognize_sign(image_path)
    print("✅ Prediction:", label)  # Print the predicted sign name

    # Display the image
    display_image(image_path)

if __name__ == "__main__":
    main()
