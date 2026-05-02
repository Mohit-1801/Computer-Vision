import cv2

# Load Haar cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

cap = cv2.VideoCapture(0)

while True:
    status, img = cap.read()
    if not status:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    if len(faces) > 0:
        (x, y, w, h) = faces[0]

        center_x = x + w // 2
        center_y = y + h // 2
        radius = w // 2

        cv2.circle(img, (center_x, center_y), radius, (0, 0, 255), 2)

    cv2.imshow("Face Detection Circle", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break