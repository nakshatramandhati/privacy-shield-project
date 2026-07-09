from flask import Flask, render_template, Response
import cv2
from detection_module import detect_faces
from privacy_module import blur_background
import threading

app = Flask(__name__)

camera = cv2.VideoCapture(0)

mode_type = "normal"
lock = threading.Lock()


def generate_frames():
    global mode_type

    while True:
        success, frame = camera.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)

        lock.acquire()

        if mode_type == "blur":
            frame = blur_background(frame)

        elif mode_type == "mask":
            frame = detect_faces(frame)

        elif mode_type == "normal":
            pass

        lock.release()

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/set_mode/<mode>')
def set_mode(mode):
    global mode_type

    lock.acquire()
    mode_type = mode
    lock.release()

    return "OK"


if __name__ == "__main__":
    app.run(debug=True, threaded=True)