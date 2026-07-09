import cv2
from detection_module import detect_faces
from privacy_module import blur_background

# Open camera
cap = cv2.VideoCapture(0)

# Default mode
mode = "blur"

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Detect faces
    faces = detect_faces(frame)

    # Apply modes
    if mode == "blur":
        frame = blur_background(frame, faces)

    elif mode == "mask":
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 0), -1)

    # Draw rectangle (optional)
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Show mode text
    cv2.putText(frame, "Mode: " + mode, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Show camera
    cv2.imshow("Privacy Shield", frame)

    # Key controls
    key = cv2.waitKey(1)

    if key == ord('b'):
        mode = "blur"

    elif key == ord('n'):
        mode = "normal"

    elif key == ord('m'):
        mode = "mask"

    elif key == 27:  # ESC key
        break

# Release camera
cap.release()
cv2.destroyAllWindows()