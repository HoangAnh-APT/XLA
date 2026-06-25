
import cv2
import face_recognition
from database import init_db, save_attendance
from export_excel import export_excel

init_db()

known_faces = []
known_names = []

# Load registered faces
import os
for file in os.listdir("images"):
    if file.endswith(".jpg") or file.endswith(".png"):
        img = face_recognition.load_image_file("images/" + file)
        enc = face_recognition.face_encodings(img)
        if enc:
            known_faces.append(enc[0])
            known_names.append(file.split(".")[0])

camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    locations = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, locations)

    for encoding, location in zip(encodings, locations):

        name = "Unknown"

        matches = face_recognition.compare_faces(
            known_faces,
            encoding
        )

        if True in matches:
            index = matches.index(True)
            name = known_names[index]
            save_attendance(name)

        top, right, bottom, left = location

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            name,
            (left, top-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

    cv2.imshow("AI Attendance", frame)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()

export_excel()
