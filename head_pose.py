

import cv2
import numpy as np


def estimate_head_pose(transformation_matrix):

    matrix = np.array(transformation_matrix)

    rotation_matrix = matrix[:3, :3].astype(np.float64)

    decomposition = cv2.RQDecomp3x3(rotation_matrix)

    angles = decomposition[0]

    pitch = angles[0]
    yaw = angles[1]
    roll = angles[2]

    return pitch, yaw, roll


def classify_head_pose(pitch, yaw, roll):

    if yaw < -15:
        horizontal = "Turned Left"

    elif yaw > 15:
        horizontal = "Turned Right"

    else:
        horizontal = "Facing Center"

    if pitch < -15:
        vertical = "Looking Up"

    elif pitch > 15:
        vertical = "Looking Down"

    else:
        vertical = "Looking Center"

    if roll < -15:
        tilt = "Tilted Left"

    elif roll > 15:
        tilt = "Tilted Right"

    else:
        tilt = "Straight"

    return horizontal, vertical, tilt
