import cv2
import os

# default camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))


fps = 20.0

output_file = "output.avi"

fourcc = cv2.VideoWriter_fourcc(*'MJPG')
out = cv2.VideoWriter(output_file, fourcc, fps, (width, height), True)

if not out.isOpened():
    print("Error: Could not create video file.")
    cap.release()
    exit()

# Mode flags
recording = False
flip_on = False

print("SPACE : Start / Stop Recording")
print("F     : Flip Video")
print("ESC   : Exit Program")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to read frame.")
        break

    # flip feature
    if flip_on:
        frame = cv2.flip(frame, 1)

    if recording:
        out.write(frame)
        cv2.circle(frame, (30, 30), 10, (0, 0, 255), -1)
        cv2.putText(frame, "REC", (50, 37),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    else:
        cv2.putText(frame, "PREVIEW", (20, 37),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # Show key instructions
    cv2.putText(frame, "SPACE: Record | F: Flip | ESC: Exit",
                (20, height - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    cv2.imshow("My Video Recorder", frame)

    key = cv2.waitKey(1) & 0xFF


    if key == 27:
        break

    elif key == 32:
        recording = not recording
        if recording:
            print("Recording started")
        else:
            print("Recording stopped")

    elif key == ord('f') or key == ord('F'):
        flip_on = not flip_on
        if flip_on:
            print("Flip filter ON")
        else:
            print("Flip filter OFF")

# Release everything
cap.release()
out.release()
cv2.destroyAllWindows()

# output file 
if os.path.exists(output_file):
    print(f"{output_file} created successfully.")
else:
    print(f"{output_file} was not created.")