#pip install --upgrade opencv-python
#pip install --upgrade numpy
#pip install opencv-python

import cv2
print(cv2.__version__)

# Define the codec and create a VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*'MJPG')
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640, 480))

# Initialize the camera
cap = cv2.VideoCapture(0)  # Change the camera index if needed

while True:
    ret, frame = cap.read()  # Read a frame from the camera

    if not ret:
        break  # Break the loop if there's an issue reading the frame

    out.write(frame)  # Write the frame to the output video

    cv2.imshow('Surveillance', frame)  # Display the frame

    # Press 'q' to exit the recording
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the VideoCapture and VideoWriter objects
cap.release()
out.release()

# Close all OpenCV windows
cv2.destroyAllWindows()
