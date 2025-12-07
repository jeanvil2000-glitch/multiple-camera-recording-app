import cv2
import threading

# Function to process a camera stream
def process_camera(ip_camera_url, output_file):
    # Initialize the IP camera capture
    cap = cv2.VideoCapture(ip_camera_url)

    # Check if the camera opened successfully
    if not cap.isOpened():
        print(f"Error: Could not open IP camera at {ip_camera_url}")
        return

    # Define the codec and create a VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter(output_file, fourcc, 20.0, (640, 480))

    while True:
        ret, frame = cap.read()  # Read a frame from the IP camera

        if not ret:
            print(f"Error: Could not read frame from {ip_camera_url}")
            break  # Break the loop if there's an issue reading the frame

        out.write(frame)  # Write the frame to the output video

        cv2.imshow(f'IP Camera - {ip_camera_url}', frame)  # Display the frame

        # Press 'q' to exit the application and save the video
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the VideoCapture and VideoWriter objects
    cap.release()
    out.release()

    cv2.destroyAllWindows()

# List of camera URLs and output file names
camera_configs = [
    ('http://your_username1:your_password1@your_ip_camera_url1', 'output1.avi'),
    ('http://your_username2:your_password2@your_ip_camera_url2', 'output2.avi'),
    
    
    # Add more camera configurations here
]

# Create and start threads for each camera
threads = []
for config in camera_configs:
    thread = threading.Thread(target=process_camera, args=config)
    thread.start()
    threads.append(thread)

# Wait for all threads to finish
for thread in threads:
    thread.join()

