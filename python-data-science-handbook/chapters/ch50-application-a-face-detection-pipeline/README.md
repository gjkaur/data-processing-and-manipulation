# Chapter 50. Application: A Face Detection Pipeline

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
End-to-end **object detection** pattern: features (HOG) + window + classifier — conceptual pipeline sklearn can prototype.

## HOG
Histogram of Oriented Gradients summarizes local edge directions (hand-engineered image feature).

## Sliding window
Scan patches at multiple positions/scales; classify **face vs not-face** (or object vs background).

## Hard negatives
Augment training with **false positives** from detector to reduce background mistakes.

## Evaluation
Precision/recall on localized boxes; **IoU** thresholds for "correct" detection.

## Modern context
Industrial detectors use **CNNs**, FPNs, anchors — this chapter teaches **pipeline thinking**, not SOTA.

## Gotchas
Class imbalance (mostly background) — balance sampling or weighted loss in real systems.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
