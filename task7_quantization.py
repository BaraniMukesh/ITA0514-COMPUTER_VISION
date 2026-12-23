"""Task 7: quantize synthetic tablet contrast to 8, 6, 5 and 4 bits."""
import cv2, numpy as np
img=np.full((120,240),180,np.uint8)
img[40:80,90:150]=170 # crack region: 10 gray levels darker
for bits in [8,6,5,4]:
    levels=2**bits
    step=256//levels
    q=(img//step)*step
    contrast=int(q[20,20])-int(q[50,100])
    cv2.imwrite(f"outputs/task7_{bits}bit.png",q)
    print(f"{bits}-bit: quantization step={step}, measured crack contrast={contrast} gray levels")
print("Saved quantized images. Evaluate with real crack images before selecting bit depth.")
