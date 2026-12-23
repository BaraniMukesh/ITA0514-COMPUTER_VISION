"""Task 1: inspection approaches. Synthetic demo; human grading needs real evaluators."""
import cv2, numpy as np, time

def kappa(a, b):
    a, b = np.asarray(a), np.asarray(b)
    labels = np.union1d(a, b)
    po = np.mean(a == b)
    pe = sum(np.mean(a == x) * np.mean(b == x) for x in labels)
    return 1.0 if pe == 1 and po == 1 else (po - pe) / (1 - pe)

def make_strip():
    im = np.full((240, 420, 3), 185, np.uint8)
    for x in [65, 155, 245, 335]:
        cv2.circle(im, (x, 120), 30, (235, 235, 235), -1)
        cv2.circle(im, (x, 120), 30, (90, 90, 90), 2)
    cv2.circle(im, (245, 120), 12, (80, 80, 80), -1) # demo defect
    return im

img = make_strip()
# B: enhancement-assisted: human still makes final decision.
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
enhanced = cv2.equalizeHist(gray)
cv2.imwrite("outputs/task1_original.png", img)
cv2.imwrite("outputs/task1_enhanced.png", enhanced)
# C: simple rule-based demonstration: dark-pixel count inside each expected tablet ROI.
decisions = []
for x in [65, 155, 245, 335]:
    roi = gray[85:155, x-35:x+35]
    dark_ratio = np.mean(roi < 110)
    decisions.append("CHECK" if dark_ratio > 0.12 else "OK")
print("Synthetic strip created: 4 expected tablet positions")
print("Rule-based ROI decisions:", decisions)
print("Example Cohen kappa (replace ratings with evaluator labels):", round(kappa([0,1,0,1],[0,1,1,1]), 3))
print("Saved outputs/task1_original.png and outputs/task1_enhanced.png")
print("Manual inspection and evaluator agreement must be recorded from real people.")
