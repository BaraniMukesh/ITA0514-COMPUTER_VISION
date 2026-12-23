"""Task 3: compare BGR, HSV and CIE Lab. Optional image path as argv[1]."""
import cv2, numpy as np, sys
if len(sys.argv)>1:
    img=cv2.imread(sys.argv[1])
    if img is None: raise SystemExit("Could not read image: "+sys.argv[1])
else:
    img=np.zeros((180,360,3),np.uint8)
    img[:,:120]=(245,245,245)       # white in BGR
    img[:,120:240]=(0,220,255)      # yellow in BGR
    img[:,240:]=(180,100,230)       # pink-like BGR
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB)
bgr_mean=img.reshape(-1,3).mean(axis=0)
hsv_mean=hsv.reshape(-1,3).mean(axis=0)
lab_mean=lab.reshape(-1,3).mean(axis=0)
# Basic illustrative masks; tune thresholds using labelled batch samples.
white=cv2.inRange(hsv,np.array([0,0,180]),np.array([180,70,255]))
yellow=cv2.inRange(hsv,np.array([15,70,70]),np.array([40,255,255]))
pink=cv2.inRange(hsv,np.array([140,40,60]),np.array([179,255,255]))
cv2.imwrite("outputs/task3_input.png",img)
cv2.imwrite("outputs/task3_white_mask.png",white)
cv2.imwrite("outputs/task3_yellow_mask.png",yellow)
cv2.imwrite("outputs/task3_pink_mask.png",pink)
print("Shape:",img.shape,"dtype:",img.dtype)
print("Mean BGR:",np.round(bgr_mean,1))
print("Mean HSV:",np.round(hsv_mean,1))
print("Mean Lab:",np.round(lab_mean,1))
print("Mask pixel counts - white/yellow/pink:",int(np.count_nonzero(white)),int(np.count_nonzero(yellow)),int(np.count_nonzero(pink)))
print("Storage (8-bit):",img.size,"bytes")
print("Saved input and masks in outputs/")
