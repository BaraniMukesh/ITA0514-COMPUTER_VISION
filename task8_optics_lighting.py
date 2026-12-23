"""Task 8: pinhole projection, perspective and flat-field correction demo."""
import cv2, numpy as np
sensor_width_mm=6.4; fov_mm=120; distance_mm=300
focal_mm=sensor_width_mm*distance_mm/fov_mm
print(f"Illustrative focal length: {focal_mm:.2f} mm (sensor width assumed {sensor_width_mm} mm)")
object_mm=8.0
for z in [300,306]:
    apparent=object_mm*300/z
    print(f"Object at {z} mm: projected size relative to 300 mm plane = {apparent:.3f} mm")
# Non-uniform illumination and flat-field correction.
y,x=np.mgrid[0:240,0:420]
illum=(0.65+0.35*(x/x.max())).astype(np.float32)
reflectance=np.full((240,420),150,np.float32)
image=np.clip(reflectance*illum,0,255).astype(np.uint8)
flat=np.clip(image.astype(np.float32)/np.maximum(illum,0.01)*np.mean(illum),0,255).astype(np.uint8)
cv2.imwrite("outputs/task8_uneven_illumination.png",image)
cv2.imwrite("outputs/task8_flatfield_corrected.png",flat)
print("Saved illumination image and flat-field corrected image.")
