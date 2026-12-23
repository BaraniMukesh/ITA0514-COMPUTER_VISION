"""Task 5: simulate motion blur, rolling-shutter skew and line-scan stacking."""
import cv2, numpy as np
speed=0.4
for exposure_ms in [0.1,1,4]:
    blur_mm=speed*(exposure_ms/1000)*1000
    print(f"Exposure {exposure_ms:g} ms -> motion blur {blur_mm:.3f} mm")
# Moving bright bar, then horizontal averaging to simulate motion blur.
scene=np.zeros((100,220),np.uint8); cv2.rectangle(scene,(80,25),(115,75),255,-1)
kernel=np.ones((1,9),np.float32)/9
blurred=cv2.filter2D(scene,-1,kernel)
# Rolling shutter: each row is shifted progressively.
rolling=np.zeros_like(scene)
for y in range(scene.shape[0]):
    shift=int(y*0.08)
    rolling[y]=np.roll(scene[y],shift)
# Line scan: acquire one row at a time and stack rows.
line_scan=np.vstack([scene[y:y+1,:] for y in range(scene.shape[0])])
cv2.imwrite("outputs/task5_global_demo.png",scene)
cv2.imwrite("outputs/task5_blur_demo.png",blurred)
cv2.imwrite("outputs/task5_rolling_demo.png",rolling)
cv2.imwrite("outputs/task5_linescan_demo.png",line_scan)
# 90 mm FOV along belt; each strip is 90 mm long.
print("Minimum frame rate for 90 mm strip at 0.4 m/s:",0.4/0.09,"frames/s")
print("Line rate for 0.1 mm along-belt sampling:",0.4/0.0001,"lines/s")
print("Saved four sensor simulation images in outputs/")
