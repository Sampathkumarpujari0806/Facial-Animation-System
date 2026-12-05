
import cv2
import mediapipe as mp
import os

from expression_detection import analyze_expression
from head_pose import estimate_head_pose, classify_head_pose


# Model path
MODEL_PATH = "models/face_landmarker.task"


# Check model file
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Face Landmarker model not found!")


# MediaPipe configuration
BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode


options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=RunningMode.VIDEO,
    num_faces=1,
    output_face_blendshapes=True,
    output_facial_transformation_matrixes=True
)


# Create Face Landmarker
with FaceLandmarker.create_from_options(options) as landmarker:

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        raise RuntimeError("Cannot access webcam")

    print("Face Landmarker Started!")
    print("Press Q to quit.")

    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Unable to capture frame")
            break

        # Mirror webcam frame
        frame = cv2.flip(frame, 1)

        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Create MediaPipe image
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Process video frame
        timestamp_ms = frame_count * 33

        result = landmarker.detect_for_video(
            mp_image,
            timestamp_ms
        )

        frame_count += 1

        # Check face detection
        if result.face_landmarks:

            landmarks = result.face_landmarks[0]

            height, width, _ = frame.shape

            # Draw facial landmarks
            for landmark in landmarks:

                x = int(landmark.x * width)
                y = int(landmark.y * height)

                cv2.circle(
                    frame,
                    (x, y),
                    1,
                    (0, 255, 0),
                    -1
                )

            # Display face detection status
            cv2.putText(
                frame,
                "Face Detected",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            # --------------------------------
            # STEP 3: FACIAL EXPRESSION ANALYSIS
            # --------------------------------

            if result.face_blendshapes:

                blendshapes = result.face_blendshapes[0]

                scores, expressions = analyze_expression(
                    blendshapes
                )

                y_position = 260

                for feature, status in expressions.items():

                    cv2.putText(
                        frame,
                        f"{feature}: {status}",
                        (20, y_position),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.65,
                        (0, 255, 255),
                        2
                    )

                    y_position += 35

            # --------------------------------
            # STEP 4: HEAD POSE ESTIMATION
            # --------------------------------

            if result.facial_transformation_matrixes:

                transformation_matrix = (
                    result.facial_transformation_matrixes[0]
                )

                pitch, yaw, roll = estimate_head_pose(
                    transformation_matrix
                )

                horizontal, vertical, tilt = classify_head_pose(
                    pitch, yaw, roll
                )

                head_info = [
                    f"Pitch: {pitch:.1f} | {vertical}",
                    f"Yaw: {yaw:.1f} | {horizontal}",
                    f"Roll: {roll:.1f} | {tilt}"
                ]

                y_position = 410

                for info in head_info:

                    cv2.putText(
                        frame,
                        info,
                        (20, y_position),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255, 100, 0),
                        2
                    )

                    y_position += 25

        else:

            cv2.putText(
                frame,
                "No Face Detected",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        # Display webcam
        cv2.imshow(
            "Facial Animation - Face Tracking",
            frame
        )

        # Quit application
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


print("Face Tracking Stopped!")

