import cv2
import numpy as np

video = cv2.VideoCapture("images.mp4")

background = None

for i in range(60):
    ret, background = video.read()
    if not ret:
        continue
    background = np.flip(background, axis=1)

while video.isOpened():
    ret, frame = video.read()
    if not ret:
        break
    frame = np.flip(frame, axis=1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 + mask2

    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)

    mask_inverse = cv2.bitwise_not(mask)

    r1 = cv2.bitwise_and(background, background, mask=mask)
    r2 = cv2.bitwise_and(frame, frame, mask=mask_inverse)

    final_output = cv2.addWeighted(r1, 1, r2, 1, 0)

    cv2.imshow("Invisible Cloak", final_output)

    if cv2.waitKey(30) & 0xFF == 27:
        break

video.release()
cv2.destroyAllWindows()