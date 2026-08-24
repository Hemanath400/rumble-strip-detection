# V1 Results - Rumble Strip Detection & Driver Warning System

## Version Information

| Item         | Value         |
| ------------ | ------------- |
| Version      | V1.0          |
| Model        | RF-DETR Small |
| Framework    | Roboflow      |
| Dataset Size | 99 Images     |
| Classes      | 1             |
| Class Name   | rumble_strip  |

---

# Dataset Summary

| Category        | Count |
| --------------- | ----- |
| Positive Images | 46    |
| Negative Images | 53    |
| Total Images    | 99    |

---

# Validation Results

| Metric    | Score  |
| --------- | ------ |
| mAP@50    | 90.1%  |
| Precision | 100.0% |
| Recall    | 90.0%  |
| F1 Score  | 94.7%  |

---

# External Video Evaluation

## Test Video Information

| Property   | Value                  |
| ---------- | ---------------------- |
| Resolution | 1920 × 804            |
| FPS        | 30                     |
| Duration   | 300 seconds            |
| Video Type | Unseen Highway Footage |

---

## Ground Truth Events

### Strip 1

Visible:

00:55 → 00:58

### Strip 2

Visible:

02:31 → 02:41

### Strip 3

Visible:

02:52 → 02:53

---

# Detection Results

## Strip 1

First Reliable Detection:

00:57

Confidence:

0.809

Detection Delay:

2.0 sec

Available Warning Time:

1.0 sec

Status:

✅ Detected

---

## Strip 2

First Reliable Detection:

02:38

Confidence:

0.668

Detection Delay:

7.0 sec

Available Warning Time:

3.0 sec

Status:

✅ Detected

---

## Strip 3

First Reliable Detection:

02:52.4

Confidence:

0.701

Detection Delay:

0.4 sec

Available Warning Time:

0.6 sec

Status:

✅ Detected

---

# Overall Evaluation

Observed Rumble Strips:

3

Detected Rumble Strips:

3

Detection Rate:

100%

---

# False Positives Observed

Potential false detections observed before actual rumble strips:

00:46.60

Confidence: 0.407

00:51.80

Confidence: 0.534

00:56.80

Confidence: 0.563

These frames should be considered for hard-negative mining in V2.

---

# Warning System

Warning Trigger:

- Confidence threshold filtering
- Temporal confirmation
- Consecutive detections required

Warning Display:

⚠ RUMBLE STRIP AHEAD

---

# Key Findings

Strengths:

- Detected all observed rumble-strip events
- Strong validation performance
- Successful deployment through Roboflow API
- Generated annotated output video

Weaknesses:

- Limited detection distance
- Warning lead time inconsistent
- Small training dataset
- Some false-positive detections

---

# V2 Objectives

1. Add hard-negative examples.
2. Add far-distance rumble-strip images.
3. Reduce false positives.
4. Improve warning lead time.
5. Evaluate on multiple unseen videos.

---

# Conclusion

V1 successfully demonstrates that rumble strips can be detected using RF-DETR object detection and that a basic driver warning system can be built using computer vision.

The model achieved 90.1% mAP@50 on validation data and detected all 3 observed rumble-strip events in an unseen highway video. Future work will focus on earlier detection and increased robustness through dataset expansion and hard-negative mining.
