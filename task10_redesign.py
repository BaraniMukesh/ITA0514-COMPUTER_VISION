"""Task 10: redesign for 0.1 mm defects and 0.8 m/s belt speed."""
speed=0.8; defect=0.1; fov_width=120; fov_length=90
print("New defect:",defect,"mm; belt speed:",speed,"m/s")
for width in [1600,3000,4000]:
    mm_px=fov_width/width
    print(f"{width}px across 120 mm -> {mm_px:.4f} mm/px, {defect/mm_px:.2f} pixels across 0.1 mm")
for exposure_ms in [0.05,0.1,0.25,1.0]:
    blur_mm=speed*exposure_ms/1000*1000
    print(f"{exposure_ms:g} ms exposure -> {blur_mm:.3f} mm motion blur")
print("Minimum frame rate for full 90 mm strip coverage:",speed/(fov_length/1000),"fps")
print("Line rate for 0.1 mm along-belt sampling:",speed/(0.1/1000),"lines/s")
print("Gate travel time:",0.3/speed,"s")
print("Strategy A: ROI and shorter exposure; cannot reveal transmission-only cracks.")
print("Strategy B: higher-resolution global shutter, short strobe and daylight-blocking hood.")
print("Strategy C: reflected-light + back-lit line-scan; best coverage of transmission-only defects,")
print("            but highest integration, calibration and cost burden.")
print("Recommendation for this changed requirement: investigate C, then verify budget/PC throughput.")
