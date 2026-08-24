# src/utils.py

import cv2
import os


def format_time(seconds):
    minutes = int(seconds // 60)
    secs = int(seconds % 60)

    return f"{minutes:02d}:{secs:02d}"


def ensure_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)


def get_video_info(video_path):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError(f"Could not open video: {video_path}")

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    duration = frame_count / fps if fps > 0 else 0

    cap.release()

    return {
        "width": width,
        "height": height,
        "fps": fps,
        "frame_count": frame_count,
        "duration": duration
    }


def draw_warning(frame, text="RUMBLE STRIP AHEAD"):
    cv2.rectangle(
        frame,
        (20, 20),
        (450, 80),
        (0, 0, 0),
        -1
    )

    cv2.putText(
        frame,
        f"WARNING: {text}",
        (35, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2,
        cv2.LINE_AA
    )

    return frame


def draw_detection(frame, x1, y1, x2, y2, confidence):


    cv2.rectangle(
        frame,
        (int(x1), int(y1)),
        (int(x2), int(y2)),
        (0, 255, 0),
        2
    )

    label = f"Rumble Strip: {confidence:.2f}"

    cv2.putText(
        frame,
        label,
        (int(x1), max(int(y1) - 10, 20)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2,
        cv2.LINE_AA
    )

    return frame