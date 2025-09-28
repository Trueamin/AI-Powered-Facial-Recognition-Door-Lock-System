import cv2
import face_recognition
import os
import time
import RPi.GPIO as GPIO

known_face_encodings = []
known_face_names = []

for filename in os.listdir("authorized_faces"):
    if filename.endswith((".jpg", ".png")):
        image = face_recognition.load_image_file(f"authorized_faces/{filename}")
        encoding = face_recognition.face_encodings(image)[0]
        known_face_encodings.append(encoding)
        known_face_names.append(filename.split('.')[0])

GPIO.setmode(GPIO.BCM)
GPIO.setup(18, GPIO.OUT)
GPIO.output(18, GPIO.LOW)

video_capture = cv2.VideoCapture(0)
access_granted = False
last_unlock_time = 0

while True:
    ret, frame = video_capture.read()
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = small_frame[:, :, ::-1]

    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
        if True in matches and (time.time() - last_unlock_time) > 5:
            GPIO.output(18, GPIO.HIGH)
            time.sleep(2)
            GPIO.output(18, GPIO.LOW)
            last_unlock_time = time.time()
            break

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
GPIO.cleanup()
