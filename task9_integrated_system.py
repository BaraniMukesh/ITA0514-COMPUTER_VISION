"""Task 9: integrated front-end estimates; replace assumptions with vendor quotes and measurements."""
configs={
 "A budget":(640,480,8,0.020,0.030),
 "B balanced":(1600,1200,8,0.045,0.040),
 "C premium":(3000,2000,12,0.080,0.060)}
fps=4; days=30
for name,(w,h,bits,proc_ms,other_ms) in configs.items():
    # Uncompressed mono-equivalent storage estimate, not camera/vendor data.
    bytes_frame=w*h*bits/8
    storage=bytes_frame*fps*86400*days
    latency=proc_ms+other_ms
    print(f"{name}: {w}x{h}, {bits}-bit; estimated latency {latency*1000:.0f} ms; "
          f"30-day raw storage {storage/1e12:.3f} TB")
print("Decision gate: measured total latency must be <= 0.6 s.")
print("Do not treat these illustrative estimates as real vendor prices or measured accuracy.")
