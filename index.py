import cv2
import serial
import time
import numpy as np

# ---------- Serial Setup ----------
# Change 'COM3' to your Arduino port (check in Device Manager)
arduino = serial.Serial('COM3', 9600)
time.sleep(2)  # wait for Arduino to initialize

# ---------- Webcam Setup ----------
cap = cv2.VideoCapture(0)
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

# ---------- Helper Function ----------
def map_range(value, left_min, left_max, right_min, right_max):
    # Linear mapping from one range to another
    return int((value - left_min) * (right_max - right_min) / (left_max - left_min) + right_min)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Using Haar Cascade for face detection
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in faces:
        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Face center x
        face_center_x = x + w // 2
        
        # Map x position to -90 to 90 degrees
        angle = map_range(face_center_x, 0, frame_width, -90, 90)
        
        # Display info
        cv2.putText(frame, f"Angle: {angle}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        # Send angle to Arduino
        arduino.write(f"{angle}\n".encode())

    cv2.imshow('Face Tracking', frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
