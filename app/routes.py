from flask import  Blueprint, request, render_template

from app.utils.image_handler import process_image
from app.utils.face_detector import FaceDetector
from app.utils.qa_engine import QAEngine

import base64

main = Blueprint('main', __name__)

face_detector = FaceDetector()
qa_engine = QAEngine()

@main.route('/', methods=['GET', 'POST'])
def index():
    player_info = ""
    result_img_data = ""
    user_question = ""
    answer = ""

    if request.method == 'POST':
        if "image" in request.files:
            image_file = request.files['image']
            
            if image_file:
                img_bytes, face_box = process_image(image_file)

                player_info, player_name = face_detector.identify(img_bytes)

                if face_box is not None:
                    result_img_data = base64.b64encode(img_bytes).decode()

                else:
                    player_info = "No face detected in the image. Plz try another image"

        elif "question" in request.form:
            user_question = request.form['question']

            player_name = request.form['player_name']
            player_info = request.form['player_info']

            result_img_data = request.form['result_img_data']

            answer = qa_engine.ask_about_person(player_name, user_question)

    return render_template('index.html', 
                           player_info=player_info, 
                           result_img_data=result_img_data, 
                           answer=answer, 
                           user_question=user_question
                           )
