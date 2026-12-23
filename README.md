# SafeCure Pharma – Computer Vision Assignment 1

Ten runnable Python/OpenCV demonstrations aligned with Tasks 1–10 of the assignment.

## Setup
```bash
python -m pip install -r requirements.txt
```
Run any program from this folder:
```bash
python task1_inspection_approaches.py
```

Each script creates a small **synthetic demonstration image/data** when real images are not supplied. This makes the programs runnable immediately. Synthetic results are for demonstrating algorithms only; they are **not real factory measurements** and must not be reported as collected experimental evidence.

## Add your own images
Create an `images` folder and place your blister-strip images there. The scripts that support an image argument accept:
```bash
python task3_colour_spaces.py images/my_strip.jpg
```
Use the same labelled dataset for fair comparisons. Keep original images unchanged for audit purposes.

## Programs
| File | Assignment task | Main execution |
|---|---|---|
| `task1_inspection_approaches.py` | Manual, assisted and automated inspection | image enhancement, simple rule, Cohen's kappa helper |
| `task2_pipeline_levels.py` | Low-, mid- and high-level pipelines | thresholding, contours, KNN demonstration |
| `task3_colour_spaces.py` | BGR, HSV and Lab colour representations | colour conversion and pixel classification |
| `task4_connectivity.py` | 4-, 8- and m-connectivity | connected components and custom m-connectivity |
| `task5_sensor_arrangements.py` | Rolling, global shutter and line scan | motion blur, row skew and line stacking simulation |
| `task6_spatial_sampling.py` | 640×480, 1600×1200 and 3000×2000 | mm/pixel, defect pixels, rate and storage |
| `task7_quantization.py` | 8-, 6-, 5- and 4-bit quantization | contrast retention and image output |
| `task8_optics_lighting.py` | optics and illumination | pinhole size calculation and flat-field correction |
| `task9_integrated_system.py` | integrated front-end comparison | timing, storage and design decision calculations |
| `task10_redesign.py` | revised 0.1 mm / 0.8 m/s requirement | blur, sampling, line rate and strategy comparison |

## Important assignment evidence still to collect
The assignment explicitly asks for at least 30 real strip images, three human evaluators over two rounds, labelled ground truth, actual measured processing times, real vendor quotations, illumination measurements, and validation on hard cases. The sample programs cannot create those real-world facts. Replace synthetic/demo results with your own measurements before final submission.
