# Feasibility Study: Reading Gole Glyphs from Photos

## 1. The Goal & Challenge
Each Gole digit represents two decimal digits (base-100) and is built from 1 of 10 main symbols plus 1 of 10 modifiers—so there are 100 unique glyph classes. Reading these from a phone photo is harder than reading clean screenshots because of glare, slight camera tilt, blur, shadows, and low-light noise. On top of that, a single missed glyph ruins the entire number.

## 2. Data Strategy (Kaggle + Synthetic)
- **Real/public baseline:** Use the Kaggle dataset (`revelly/gole-numerals-dataset`) as the primary reference for training and validation (after verifying its licence terms).
- **Synthetic expansion:** When I need more variety across all 100 classes, I would render extra images programmatically using Python (Pillow) and the official `GoleStandard` TTF font from `fonts/PUA` (from `github.com/esetu-solutions/gole-number-system-fonts`). No hand-drawn shapes, because tiny stroke errors would teach the model the wrong glyph.
- **Labeling:** Keep labels tied strictly to `@gole-number-system/gole-core` (`toGole`, `golePairs`, `fromGole`) via shared JSON test vectors so the ground truth never drifts.
- **Splits:** Split by whole printed sequence/tag (not random crops) so test images don't leak into training.

## 3. Data Augmentation (Simulating Phone Photos)
Clean font renders alone won't generalize to a phone camera. I would apply realistic augmentations during training:
- Slight perspective tilt and rotation (maybe ±10–15 degrees)
- Motion blur and mild out-of-focus blur
- Uneven lighting, shadows, and glare patches
- Paper/print texture noise, slight ink bleed, and JPEG compression artifacts
- Random scale and margin padding so tags at different distances still get read

## 4. Model Choice
I'd start simple and compare two practical approaches:
1. **Detection + Single-Glyph Classifier (Baseline):** First detect/crop each Gole glyph box (using a lightweight detector like YOLOv8n or simple contour/thresholding on clean tags), then classify each crop into 1 of 100 classes with a small CNN (like MobileNetV3-Small or ResNet-18). This is fast, easy to debug, and lets you inspect exactly which modifier or main symbol gets confused.
2. **End-to-End Sequence / OCR Model (If glyphs touch or tags are dense):** A lightweight CRNN or fine-tuned vision-language/OCR head that reads a whole row of Gole digits at once. Worth testing only if the two-stage pipeline struggles with tightly spaced digits.

Because every Gole digit is a combination of 10 main symbols × 10 modifiers, an interesting follow-up experiment is a **multi-task head** (predicting the main symbol and modifier separately instead of 100 flat classes), which could improve accuracy when some combinations have fewer samples.

## 5. Evaluation Metrics
Evaluating only "overall pixel accuracy" hides the real user experience, so I'd track both:
- **Per-glyph accuracy & macro-F1:** Checks how well each of the 100 classes is recognized, catching rare classes that might get ignored.
- **Whole-number exact match rate:** If a tag has 3 Gole digits (6 decimal digits), all 3 must be right for the read to count as a pass. This is the metric that actually matters for real use (like shopping bills or logistics tags).
- **Confusion matrix:** Specifically checking whether the model confuses similar modifiers more often than main symbols.
- **Latency on a typical phone/CPU:** Making sure inference is quick enough for live scanning.

## 6. What Is Unknown from Public Material (& How I'd Resolve It)
- **Exact distribution of the Kaggle dataset:** Public text alone doesn't guarantee all 100 classes are balanced, or how many real-world photos vs. clean renders it has. *How to resolve:* Download and inspect class counts and image styles first; fill any weak classes with synthetic font renders.
- **Real-world print constraints:** Public demos are digital, so we don't yet know typical tag sizes, fonts/weights used in the wild, minimum DPI, or whether Gole numbers ever appear handwritten. *How to resolve:* Collect a small held-out test set of ~100–200 real phone photos of printed tags in different lighting conditions before claiming production readiness.
- **Edge cases in notation:** Public docs focus on standard base-100 positive numbers; things like punctuation, negative signs, decimals, or mixed decimal+Gole text aren't fully spelled out for OCR. *How to resolve:* Flag unsupported/low-confidence characters in the app and ask the user to rescan rather than guessing.
- **No official Python package yet:** Currently there's no official Python package on eSetu's integration page. *How to resolve:* Use a thin Python adapter mirroring `gole-core` names and cross-check it against Node-generated JSON test vectors.
