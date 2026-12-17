# Phase 2: draft image acquisition and processing (USB camera)
import cv2
import time

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    print("Camera not available")
    exit()

while True:
    start = time.time()
    ret, frame = camera.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape[:2]
    surface = gray[h // 2:h, 0:w]

    cv2.imshow("Original frame", frame)
    cv2.imshow("Surface ROI", surface)
    print("Frame acquisition and processing time (s):", time.time() - start)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        cv2.imwrite("surface_sample.jpg", surface)
    if key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
