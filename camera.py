

import cv2

cam = cv2.VideoCapture(0)

if not cam.isOpened():
  print("Camera not opened")

while True:
  ok, img = cam.read()
  if not ok:
    break

  cv2.imshow("Camera", img)

  if cv2.waitKey(1) & 0xFF == ord("q"):
    break

cam.release()
cv2.destroyAllWindows()
