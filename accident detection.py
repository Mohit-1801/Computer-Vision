import cv2
import time
import winsound

# Load cascades
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

cap = cv2.VideoCapture(0)

sleep_start = 0
alarm_on = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:

        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)

        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray, 1.2, 5)

        # Draw eyes
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex,ey), (ex+ew,ey+eh), (0,255,0), 2)

        # -------- DROWSINESS DETECTION --------
        if len(eyes) <= 1:
            if sleep_start == 0:
                sleep_start = time.time()

            elapsed = time.time() - sleep_start

            if elapsed > 2:
                cv2.putText(frame, "DROWSY!", (50,50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

                if not alarm_on:
                    winsound.Beep(1200, 700)
                    alarm_on = True
        else:
            sleep_start = 0
            alarm_on = False

        # -------- DISTRACTION DETECTION --------
        center_x = x + w // 2

        if center_x < 200 or center_x > 450:
            cv2.putText(frame, "DISTRACTED!", (50,100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

            if not alarm_on:
                winsound.Beep(1000, 500)
                alarm_on = True
        else:
            # Reset alarm when normal
            if len(eyes) > 1:
                alarm_on = False

    cv2.imshow("Driver Behaviour System", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()