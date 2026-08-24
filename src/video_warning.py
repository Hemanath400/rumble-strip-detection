import cv2
from inference_sdk import InferenceHTTPClient
import os



client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="9y9uDeGfnHMZnj2XAlFg"
)

WORKSPACE = "hemanath-t"

WORKFLOW = (
    "rumble-strip-detection-vrumble-strip-detection-2-"
    "rfdetr-small-t1-logic"
)

VIDEO = "videoplayback (1).mp4"


CONFIDENCE_THRESHOLD = 0.60

# Require detections in consecutive processed frames
REQUIRED_CONSECUTIVE = 2

# Process 5 frames per second
INFERENCE_FPS = 5


events = [
    {
        "name": "Strip 1",
        "start": 45,
        "end": 58,
    },
    {
        "name": "Strip 2",
        "start": 141,
        "end": 161,
    },
    {
        "name": "Strip 3",
        "start": 162,
        "end": 173,
    }
]


cap = cv2.VideoCapture(VIDEO)

if not cap.isOpened():
    raise RuntimeError("Could not open input video.")

fps = cap.get(cv2.CAP_PROP_FPS)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

print(f"Video: {width}x{height}")
print(f"FPS: {fps}")



OUTPUT_AVI = "rumble_strip_warning.avi"
OUTPUT_MP4 = "rumble_strip_warning.mp4"

fourcc = cv2.VideoWriter_fourcc(*"XVID")

out = cv2.VideoWriter(
    OUTPUT_AVI,
    fourcc,
    INFERENCE_FPS,
    (width, height)
)

if not out.isOpened():
    raise RuntimeError("Could not create output video.")



for event in events:

    print("\n" + "=" * 60)
    print(event["name"])
    print("=" * 60)

    start_frame = int(event["start"] * fps)
    end_frame = int(event["end"] * fps)

    cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)

    frame_number = start_frame

    consecutive_detections = 0

    warning_active = False

    while frame_number <= end_frame:

        ret, frame = cap.read()

        if not ret:
            break


        if frame_number % max(1, int(fps / INFERENCE_FPS)) != 0:

            frame_number += 1
            continue

        timestamp = frame_number / fps

        cv2.imwrite("temp_frame.jpg", frame)

        best_prediction = None
        best_confidence = 0.0


        try:

            result = client.run_workflow(
                workspace_name=WORKSPACE,
                workflow_id=WORKFLOW,
                images={
                    "image": "temp_frame.jpg"
                },
                use_cache=False
            )

            predictions = result[0]["predictions"]["predictions"]

            for prediction in predictions:

                if prediction["class"] != "rumble_strip":
                    continue

                confidence = prediction["confidence"]

                if confidence > best_confidence:

                    best_confidence = confidence
                    best_prediction = prediction

        except Exception as e:

            print(
                f"Inference error at {timestamp:.2f}s: {e}"
            )

            frame_number += 1
            continue


        if best_confidence >= CONFIDENCE_THRESHOLD:

            consecutive_detections += 1

        else:

            consecutive_detections = 0
            warning_active = False

        # Trigger warning after consecutive detections

        if consecutive_detections >= REQUIRED_CONSECUTIVE:

            warning_active = True


        if best_prediction is not None:

            x = best_prediction["x"]
            y = best_prediction["y"]

            w = best_prediction["width"]
            h = best_prediction["height"]

            x1 = int(x - w / 2)
            y1 = int(y - h / 2)

            x2 = int(x + w / 2)
            y2 = int(y + h / 2)

            # Draw box only for reasonably confident detections

            if best_confidence >= CONFIDENCE_THRESHOLD:

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    3
                )

                label = (
                    f"Rumble Strip "
                    f"{best_confidence:.0%}"
                )

                cv2.putText(
                    frame,
                    label,
                    (x1, max(y1 - 10, 30)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )



        if warning_active:

            # Warning banner

            cv2.rectangle(
                frame,
                (0, 0),
                (width, 80),
                (0, 0, 0),
                -1
            )

            cv2.putText(
                frame,
                "RUMBLE STRIP AHEAD",
                (40, 55),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0, 255, 255),
                4
            )



        minutes = int(timestamp // 60)
        seconds = timestamp % 60

        time_text = (
            f"{minutes:02d}:{seconds:05.2f}"
        )

        cv2.putText(
            frame,
            time_text,
            (width - 180, height - 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )



        out.write(frame)

        print(
            f"{time_text} | "
            f"confidence={best_confidence:.3f} | "
            f"consecutive={consecutive_detections} | "
            f"warning={warning_active}"
        )

        frame_number += 1



cap.release()
out.release()

if os.path.exists("temp_frame.jpg"):
    os.remove("temp_frame.jpg")

print("\nInference finished.")
print(f"AVI output: {OUTPUT_AVI}")



print("\nConverting to H.264 MP4...")

os.system(
    f'ffmpeg -y -i "{OUTPUT_AVI}" '
    f'-c:v libx264 '
    f'-pix_fmt yuv420p '
    f'-movflags +faststart '
    f'"{OUTPUT_MP4}"'
)

print("DONE")
print(f"Output video: {OUTPUT_MP4}")