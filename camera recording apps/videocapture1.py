import cv2

# Define the codec and create a VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*'XVID')  # You can change the codec as needed
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640, 480))  # Set your desired output filename, codec, FPS, and frame size

# Define a video capture object
vid = cv2.VideoCapture(0)

while True:
    # Capture the video frame by frame
    ret, frame = vid.read()

    # Display the resulting frame
    cv2.imshow('frame', frame)

    # Write the frame to the output video
    out.write(frame)

    # The 'q' button is set as the quitting button; you may use any desired button
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video capture and writer objects
vid.release()
out.release()

# Destroy all the windows
cv2.destroyAllWindows()

