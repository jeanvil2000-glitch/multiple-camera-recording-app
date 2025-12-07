#Camera URL Format: Ensure that the camera's streaming URL format is correct for the chosen protocol (e.g., HTTP, RTSP

import cv2

# Replace 'your_ip_camera_url' with the actual URL of your IP camera stream
#ip_camera_url = 'your_ip_camera_url'
#ip_camera_url = 'http://192.168.0.110'
#ip_camera_url = 'http://192.168.0.105'
#ip_camera_url = 'http://192.168.0.104'
#ip_camera_url = 'http://192.168.0.102'
ip_camera_url = 'http://your_username:your_password@your_ip_camera_url'

# Replace 'your_ip_camera_url', 'your_username', and 'your_password' with your camera's details
ip_camera_url = 'http://your_username:your_password@your_ip_camera_url'

# Initialize the IP camera capture
cap = cv2.VideoCapture(ip_camera_url)

# Check if the camera opened successfully
if not cap.isOpened():
    print("Error: Could not open IP camera.")
    exit()

# Define the codec and create a VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*'XVID')
output_file = 'output.avi'
out = cv2.VideoWriter(output_file, fourcc, 20.0, (640, 480))

while True:
    ret, frame = cap.read()  # Read a frame from the IP camera

    if not ret:
        print("Error: Could not read frame.")
        break  # Break the loop if there's an issue reading the frame

    out.write(frame)  # Write the frame to the output video

    cv2.imshow('IP Camera', frame)  # Display the frame

    # Press 'q' to exit the application and save the video
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the VideoCapture and VideoWriter objects
cap.release()
out.release()

# Close all OpenCV windows
cv2.destroyAllWindows()