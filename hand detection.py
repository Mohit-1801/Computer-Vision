import cv2

# Load the pre-trained Haar cascade for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
hand_cascade = cv2.CascadeClassifier('palm.xml')
print("Hand cascade loaded:", not hand_cascade.empty())

print('done')
# Function to perform face detection
#def detect_single_face(image_path):
    # Read the image
cap=cv2.VideoCapture(0)
while True:
        status,img=cap.read()
        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        # Perform face detection
        hands = hand_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
            # Check if at least one face is detected
        if len(hands) > 0:
                # Draw rectangle around the first detected face
                (x, y, w, h) = hands[0]

                center = (x + w // 2, y + h // 2)
                radius = w//2
                cv2.circle(img, center, radius, (0, 0, 255), 2)


                # Display the image with the detected face

                cv2.waitKey(1)
        else:
                print("No hand detected in the provided image.")

        cv2.imshow('Detected hand', img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
                break
# Example usage
#image_path = 'Zee3.jpg'
#detect_single_face(image_path)
