# Python Computer Vision Example (main.py)
import cv2
import numpy as np
import os

def create_sample_image(filename):
    img = np.zeros((200, 200, 3), dtype=np.uint8)
    cv2.rectangle(img, (50, 50), (150, 150), (255, 0, 0), -1)
    cv2.circle(img, (100, 100), 40, (0, 255, 0), -1)
    cv2.putText(img, 'CV', (60, 120), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
    cv2.imwrite(filename, img)
    print(f"Sample image saved as {filename}")

def process_image(filename):
    img = cv2.imread(filename)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    cv2.imwrite('edges.png', edges)
    blurred = cv2.GaussianBlur(img, (11,11), 0)
    cv2.imwrite('blurred.png', blurred)
    print("Processed images saved: edges.png, blurred.png")

def main():
    sample = 'sample.png'
    if not os.path.exists(sample):
        create_sample_image(sample)
    process_image(sample)
    print("All done. Check the output images.")

if __name__ == "__main__":
    main()
