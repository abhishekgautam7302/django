from deepface import DeepFace
import cv2, os

def recognize_face(image_path):
    try:
        if not os.path.exists(image_path):
            return None

        result = DeepFace.find(
            img_path=image_path,
            db_path="media/images",
            enforce_detection=False
        )

        if len(result) > 0 and not result[0].empty:
            matched_name = os.path.basename(
                result[0].iloc[0]['identity']
            ).split(".")[0]

            return matched_name
        return None
    except Exception as e:
        print("DeepFace Error:", e)
        return None
