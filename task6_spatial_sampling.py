"""Task 6: spatial sampling and storage calculations."""
width_mm=120.0; defect_mm=0.4; fps=4; days=30
for w,h in [(640,480),(1600,1200),(3000,2000)]:
    mm_px=width_mm/w
    px_defect=defect_mm/mm_px
    bytes_frame=w*h*3 # 8-bit BGR
    daily=bytes_frame*fps*3600*24
    total=daily*days
    print(f"{w}x{h}: {mm_px:.4f} mm/px, {px_defect:.2f} px across defect, "
          f"{bytes_frame/1e6:.2f} MB/frame, {total/1e12:.3f} TB/30 days")
print("Frame rate for 90 mm FOV and 0.4 m/s:",0.4/0.09,"fps (minimum coverage estimate)")
print("Nyquist-style practical target: 3-4 pixels across 0.4 mm defect.")
