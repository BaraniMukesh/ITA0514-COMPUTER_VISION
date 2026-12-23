"""Task 2: compare low-, mid- and high-level processing."""
import cv2, numpy as np
img = np.full((240, 420, 3), 180, np.uint8)
for x in [65,155,245,335]:
    cv2.circle(img,(x,120),30,(240,240,240),-1)
cv2.circle(img,(245,120),12,(65,65,65),-1)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray,(5,5),0)
_, binary = cv2.threshold(blur,210,255,cv2.THRESH_BINARY)
low_defect = np.count_nonzero(gray < 100) > 400
contours,_ = cv2.findContours(binary,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
tablet_regions = [c for c in contours if 1500 < cv2.contourArea(c) < 4000]
features = np.array([[cv2.contourArea(c)] for c in tablet_regions],np.float32)
# KNN is demonstrated with small illustrative training data, not a validated classifier.
knn = cv2.ml.KNearest_create()
train = np.array([[2500],[2800],[3300],[100]],np.float32)
labels = np.array([[0],[0],[0],[1]],np.float32)
knn.train(train,cv2.ml.ROW_SAMPLE,labels)
pred = []
for f in features:
    _, result, _, _ = knn.findNearest(f.reshape(1,1), k=1)
    pred.append("DEFECT" if int(result[0,0]) == 1 else "TABLET")
cv2.imwrite("outputs/task2_binary.png",binary)
print("Low-level dark-pixel rule:", "DEFECT" if low_defect else "OK")
print("Mid-level tablet-like contours:",len(tablet_regions))
print("High-level KNN illustrative labels:",pred)
print("Saved outputs/task2_binary.png")
