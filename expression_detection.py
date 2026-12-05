

def extract_blendshape_scores(blendshapes):
    scores = {}

    for item in blendshapes:
        scores[item.category_name] = item.score

    return scores


def detect_eye_blink(scores):
    left_eye = scores.get("eyeBlinkLeft", 0)
    right_eye = scores.get("eyeBlinkRight", 0)

    threshold = 0.50

    if left_eye > threshold or right_eye > threshold:
        return "Blink"

    return "Eyes Open"


def detect_mouth(scores):
    jaw_open = scores.get("jawOpen", 0)

    if jaw_open > 0.06:
        return "Mouth Open"

    return "Mouth Closed"


def detect_smile(scores):
    left_smile = scores.get("mouthSmileLeft", 0)
    right_smile = scores.get("mouthSmileRight", 0)

    average_smile = (left_smile + right_smile) / 2

    if average_smile > 0.15:
        return "Smiling"

    return "Neutral"


def detect_eyebrows(scores):
    brow_up = scores.get("browInnerUp", 0)

    brow_down_left = scores.get("browDownLeft", 0)
    brow_down_right = scores.get("browDownRight", 0)

    if brow_up > 0.40:
        return "Eyebrows Raised"

    elif brow_down_left > 0.40 or brow_down_right > 0.40:
        return "Eyebrows Lowered"

    return "Normal Eyebrows"


def analyze_expression(blendshapes):

    scores = extract_blendshape_scores(blendshapes)

    expressions = {
        "eye": detect_eye_blink(scores),
        "mouth": detect_mouth(scores),
        "smile": detect_smile(scores),
        "eyebrows": detect_eyebrows(scores)
    }

    return scores, expressions

