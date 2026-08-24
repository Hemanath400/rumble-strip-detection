import cv2
from inference_sdk import InferenceHTTPClient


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


events = [
    {
        "name": "Strip 1",
        "start": 45,
        "end": 58,
        "visible": 55,
        "reached": 58
    },
    {
        "name": "Strip 2",
        "start": 141,
        "end": 161,
        "visible": 151,
        "reached": 161
    },
    {
        "name": "Strip 3",
        "start": 162,
        "end": 173,
        "visible": 172,
        "reached": 173
    }
]


CONFIDENCE_THRESHOLD = 0.60


cap = cv2.VideoCapture(VIDEO)

if not cap.isOpened():
    raise RuntimeError("Could not open video")

fps = cap.get(cv2.CAP_PROP_FPS)

print(f"Video FPS: {fps}")
print()


for event in events:

    print("=" * 60)
    print(event["name"])
    print("=" * 60)

    start_frame = int(event["start"] * fps)
    end_frame = int(event["end"] * fps)

    cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)

    frame_number = start_frame

    first_detection = None
    first_confidence = None

    # Process approximately 5 FPS
    frame_interval = max(1, int(fps / 5))

    while frame_number <= end_frame:

        ret, frame = cap.read()

        if not ret:
            break

        if frame_number % frame_interval != 0:
            frame_number += 1
            continue

        timestamp = frame_number / fps

        cv2.imwrite("temp_frame.jpg", frame)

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

            best_confidence = 0

            for prediction in predictions:

                if prediction["class"] != "rumble_strip":
                    continue

                confidence = prediction["confidence"]

                if confidence > best_confidence:
                    best_confidence = confidence

            if best_confidence > 0:

                minutes = int(timestamp // 60)
                seconds = timestamp % 60

                print(
                    f"{minutes:02d}:{seconds:05.2f} "
                    f"→ confidence: {best_confidence:.3f}"
                )

            # First reliable detection
            if (
                first_detection is None
                and best_confidence >= CONFIDENCE_THRESHOLD
            ):

                first_detection = timestamp
                first_confidence = best_confidence

        except Exception as e:

            print(
                f"Error at frame {frame_number}: {e}"
            )

        frame_number += 1



    print()

    if first_detection is not None:

        visible = event["visible"]
        reached = event["reached"]

        detection_delay = first_detection - visible
        warning_time = reached - first_detection

        print(
            f"First reliable detection: "
            f"{first_detection:.2f}s"
        )

        print(
            f"Confidence: "
            f"{first_confidence:.3f}"
        )

        print(
            f"Detection delay after visibility: "
            f"{detection_delay:.2f}s"
        )

        print(
            f"Available warning time: "
            f"{warning_time:.2f}s"
        )

    else:

        print(
            "❌ No reliable detection "
            f"(confidence >= {CONFIDENCE_THRESHOLD})"
        )

    print()


cap.release()

print("Evaluation complete.")