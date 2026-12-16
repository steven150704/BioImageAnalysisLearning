# BioImageAnalysisLearning

Practice exercises I did while learning bioimage analysis, in preparation for
muscle fiber image analysis. Not a finished project.

## What's here
- `makingcircels.ipynb` – generates a synthetic image of random circles
  (Gaussian-distributed radii, random positions) with scikit-image.
- `random_circles.tiff` – the image the notebook produces.
- `simulatedcellsquant.py` – runs ImageJ (via PyImageJ) to binarize an image,
  split touching objects with Watershed, and measure objects with Analyze
  Particles. Prompts for an input file and saves a results CSV.
- `simulated cells.png` – example fluorescence-style image of simulated cells.
- `results_random_circles.csv`, `Results_simulatedcell.csv` – measurement
  output (object areas).

## What I practiced
Making synthetic test images, thresholding, watershed segmentation, and
exporting particle measurements to CSV.

## Known limitations
- The saved circle image contains one extra test circle from an earlier
  notebook cell, so it has 21 circles, not 20.
- Ground truth (circle centers and radii) isn't saved, so detections aren't
  scored against it.
- Requires Fiji/ImageJ and PyImageJ for the script.
