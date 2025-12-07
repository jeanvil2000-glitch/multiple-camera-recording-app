import cv2
import multiprocessing

# Load the pre-trained Haar Cascade Classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Define a function to capture frames from a camera, perform face detection, and save to a video file
def capture_camera(camera_index, output_file):
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')
    out = cv2.VideoWriter(output_file, fourcc, 20.0, (640, 480))

    cap = cv2.VideoCapture(camera_index)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        # Convert the frame to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces in the frame
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        # Draw rectangles around the detected faces
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        out.write(frame)

        cv2.imshow(f'Camera {camera_index}', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # Define camera indices and output file names for each camera
    cameras = [
        (0, 'output1.avi'),
        (1, 'output2.avi')
        # Add more cameras here if needed
    ]

    # Create separate processes for each camera
    processes = []
    for camera_index, output_file in cameras:
        process = multiprocessing.Process(target=capture_camera, args=(camera_index, output_file))
        processes.append(process)
        process.start()

    # Wait for all processes to finish
    for process in processes:
        process.join()
        
        
