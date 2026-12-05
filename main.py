

import os
import time

import cv2
import mediapipe as mp
import numpy as np
import pygame

from expression_detection import analyze_expression
from head_pose import estimate_head_pose, classify_head_pose


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "face_landmarker.task"
)

ASSET_DIR = os.path.join(BASE_DIR, "assets")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Face Landmarker model not found!")


avatar_files = {
    "neutral": "neutral.png",
    "blink": "blink.png",
    "smile": "smile.png",
    "mouth_open": "mouth_open.png",
    "eyebrows_up": "eyebrows_up.png",
    "yaw_left": "head_left.png",
    "yaw_right": "head_right.png",
    "pitch_up": "head_up.png",
    "pitch_down": "head_down.png",
    "roll_left": "head_tilt_left.png",
    "roll_right": "head_tilt_right.png"
}


# --------------------------------------------------
# PYGAME INITIALIZATION
# --------------------------------------------------

pygame.init()

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 760

screen = pygame.display.set_mode(
    (WINDOW_WIDTH, WINDOW_HEIGHT)
)

pygame.display.set_caption(
    "Real-Time Facial Motion Tracking and 2D Avatar Animation"
)

clock = pygame.time.Clock()

title_font = pygame.font.SysFont("Arial", 27, bold=True)
heading_font = pygame.font.SysFont("Arial", 20, bold=True)
normal_font = pygame.font.SysFont("Arial", 17)
small_font = pygame.font.SysFont("Arial", 14)


# Interface colors
BACKGROUND = (20, 24, 35)
PANEL = (31, 38, 53)
WHITE = (245, 247, 250)
LIGHT_BLUE = (110, 180, 255)
GREEN = (80, 210, 145)
GRAY = (170, 180, 195)


# --------------------------------------------------
# LOAD AVATAR IMAGES
# --------------------------------------------------

avatar_images = {}

for key, filename in avatar_files.items():

    image_path = os.path.join(ASSET_DIR, filename)

    if not os.path.exists(image_path):
        raise FileNotFoundError(
            f"Avatar image not found: {image_path}"
        )

    avatar_images[key] = pygame.image.load(
        image_path
    ).convert_alpha()


# --------------------------------------------------
# MEDIAPIPE INITIALIZATION
# --------------------------------------------------

BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = FaceLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=MODEL_PATH
    ),
    running_mode=RunningMode.VIDEO,
    num_faces=1,
    output_face_blendshapes=True,
    output_facial_transformation_matrixes=True
)

landmarker = FaceLandmarker.create_from_options(options)


# --------------------------------------------------
# WEBCAM INITIALIZATION
# --------------------------------------------------

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    landmarker.close()
    pygame.quit()
    raise RuntimeError("Unable to open webcam!")


# --------------------------------------------------
# AVATAR SELECTION
# --------------------------------------------------

def select_avatar(expressions, horizontal, vertical, tilt):

    # Facial expression priority
    if expressions["eye"] == "Blink":
        return "blink"

    if expressions["mouth"] == "Mouth Open":
        return "mouth_open"

    if expressions["smile"] == "Smiling":
        return "smile"

    if expressions["eyebrows"] == "Eyebrows Raised":
        return "eyebrows_up"

    # Head movement
    if horizontal == "Turned Left":
        return "yaw_left"

    if horizontal == "Turned Right":
        return "yaw_right"

    if vertical == "Looking Up":
        return "pitch_up"

    if vertical == "Looking Down":
        return "pitch_down"

    if tilt == "Tilted Left":
        return "roll_left"

    if tilt == "Tilted Right":
        return "roll_right"

    return "neutral"


# --------------------------------------------------
# DRAWING FUNCTIONS
# --------------------------------------------------

def draw_text(text, font, color, x, y):

    text_surface = font.render(
        str(text), True, color
    )

    screen.blit(text_surface, (x, y))


def draw_avatar(avatar_key):

    avatar = avatar_images[avatar_key]

    original_width, original_height = avatar.get_size()

    max_width = 480
    max_height = 430

    scale = min(
        max_width / original_width,
        max_height / original_height
    )

    new_width = int(original_width * scale)
    new_height = int(original_height * scale)

    resized_avatar = pygame.transform.smoothscale(
        avatar,
        (new_width, new_height)
    )

    x = 945 - new_width // 2
    y = 365 - new_height // 2

    screen.blit(resized_avatar, (x, y))


def draw_interface(
    camera_surface,
    avatar_key,
    expressions,
    horizontal,
    vertical,
    tilt,
    tracking
):

    screen.fill(BACKGROUND)

    # Main title
    draw_text(
        "REAL-TIME FACIAL MOTION TRACKING",
        title_font,
        WHITE,
        30,
        25
    )

    draw_text(
        "Live Facial Expressions and 2D Avatar Animation",
        small_font,
        GRAY,
        32,
        65
    )

    # Camera panel
    pygame.draw.rect(
        screen,
        PANEL,
        (25, 105, 610, 500),
        border_radius=15
    )

    draw_text(
        "LIVE CAMERA",
        heading_font,
        LIGHT_BLUE,
        45,
        120
    )

    if camera_surface is not None:
        screen.blit(camera_surface, (40, 155))

    # Avatar panel
    pygame.draw.rect(
        screen,
        PANEL,
        (655, 105, 600, 500),
        border_radius=15
    )

    draw_text(
        "2D AVATAR ANIMATION",
        heading_font,
        LIGHT_BLUE,
        680,
        120
    )

    draw_avatar(avatar_key)

    # Information panel
    pygame.draw.rect(
        screen,
        PANEL,
        (25, 625, 1230, 105),
        border_radius=15
    )

    status_color = GREEN if tracking else GRAY

    draw_text(
        "TRACKING:",
        normal_font,
        WHITE,
        45,
        645
    )

    draw_text(
        "ACTIVE" if tracking else "NO FACE DETECTED",
        normal_font,
        status_color,
        135,
        645
    )

    draw_text(
        f"Expression: {expressions['smile']}",
        normal_font,
        WHITE,
        340,
        645
    )

    draw_text(
        f"Eyes: {expressions['eye']}",
        normal_font,
        WHITE,
        600,
        645
    )

    draw_text(
        f"Mouth: {expressions['mouth']}",
        normal_font,
        WHITE,
        810,
        645
    )

    draw_text(
        f"Eyebrows: {expressions['eyebrows']}",
        normal_font,
        WHITE,
        1010,
        645
    )

    draw_text(
        f"Head Direction: {horizontal}",
        small_font,
        GRAY,
        45,
        690
    )

    draw_text(
        f"Vertical: {vertical}",
        small_font,
        GRAY,
        390,
        690
    )

    draw_text(
        f"Head Tilt: {tilt}",
        small_font,
        GRAY,
        700,
        690
    )

    draw_text(
        f"Avatar: {avatar_key.replace('_', ' ').title()}",
        small_font,
        GRAY,
        980,
        690
    )

    pygame.display.flip()


# --------------------------------------------------
# DEFAULT VALUES
# --------------------------------------------------

avatar_key = "neutral"

expressions = {
    "eye": "Eyes Open",
    "mouth": "Mouth Closed",
    "smile": "Neutral",
    "eyebrows": "Normal Eyebrows"
}

horizontal = "Facing Center"
vertical = "Looking Center"
tilt = "Straight"

last_timestamp = 0


# --------------------------------------------------
# MAIN REAL-TIME LOOP
# --------------------------------------------------

running = True

try:

    while running:

        # Handle Pygame events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_q:
                    running = False

        if not running:
            break

        # Capture webcam frame
        ret, frame = cap.read()

        if not ret:
            continue

        # Mirror camera
        frame = cv2.flip(frame, 1)

        # Prepare MediaPipe image
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Generate increasing timestamp
        timestamp_ms = time.monotonic_ns() // 1_000_000

        if timestamp_ms <= last_timestamp:
            timestamp_ms = last_timestamp + 1

        last_timestamp = timestamp_ms

        # Run face tracking
        results = landmarker.detect_for_video(
            mp_image,
            timestamp_ms
        )

        tracking = False

        # Process face results
        if results.face_blendshapes and results.facial_transformation_matrixes:

            tracking = True

            blendshapes = results.face_blendshapes[0]

            transformation_matrix = (
                results.facial_transformation_matrixes[0]
            )

            # Facial expression detection
            _, expressions = analyze_expression(
                blendshapes
            )

            # Head pose detection
            pitch, yaw, roll = estimate_head_pose(
                transformation_matrix
            )

            horizontal, vertical, tilt = classify_head_pose(
                pitch,
                yaw,
                roll
            )

            # Select corresponding avatar
            avatar_key = select_avatar(
                expressions,
                horizontal,
                vertical,
                tilt
            )

        else:

            # Reset when face is not detected
            avatar_key = "neutral"

            expressions = {
                "eye": "Eyes Open",
                "mouth": "Mouth Closed",
                "smile": "Neutral",
                "eyebrows": "Normal Eyebrows"
            }

            horizontal = "Facing Center"
            vertical = "Looking Center"
            tilt = "Straight"

        # Prepare camera image for Pygame
        camera_rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        camera_surface = pygame.surfarray.make_surface(
            np.transpose(camera_rgb, (1, 0, 2))
        )

        # Resize camera feed to fit the left panel
        camera_surface = pygame.transform.smoothscale(
            camera_surface, (570, 427)
        )

        # Display complete interface
        draw_interface(
            camera_surface,
            avatar_key,
            expressions,
            horizontal,
            vertical,
            tilt,
            tracking
        )

        clock.tick(30)


# --------------------------------------------------
# CLEAN SHUTDOWN
# --------------------------------------------------

finally:

    cap.release()

    landmarker.close()

    pygame.quit()
