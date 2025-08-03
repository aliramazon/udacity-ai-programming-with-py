"""
Confusion Matrix Terms:

- True Positive (TP):
  Model predicts spam, and the email is actually spam.

- False Positive (FP) – Type I Error:
  Model predicts spam, but the email is actually NOT spam.

- False Negative (FN) – Type II Error:
  Model predicts not spam, but the email is actually spam.

- True Negative (TN):
  Model predicts not spam, and the email is actually NOT spam.
"""

"""
We have 100 emails:
  - Actual spam (positive) = 20
  - Actual not spam (negative) = 80

The model predicts:
  - Predicted spam = 25
    - 15 are actually spam → True Positives (TP) = 15
    - 10 are not spam → False Positives (FP) = 10

Predicted not spam = 75
  - 5 are actually spam → False Negatives (FN) = 5
  - 70 are not spam → True Negatives (TN) = 70
"""

"""
Precision Calculation:
- Precision measures the accuracy of the positive predictions.
- Formula: Precision = TP / (TP + FP)
- It is the ratio of true positive predictions to the total predicted positives (true positives + false positives).

Recall Calculation:
- Recall measures the model's ability to capture all positive instances.
- Formula: Recall = TP / (TP + FN)
- It is the ratio of true positive predictions to the actual positives (true positives + false negatives).

Example (Spam Detection):
    TP = 15  # Correctly predicted spam
    FP = 10  # Predicted spam but actually not spam
    FN = 5   # Actual spam but predicted as not spam

    Precision = 15 / (15 + 10) = 0.6  (60%) =>  Meaning: Out of all emails predicted as spam, 60% were actually spam.
    Recall    = 15 / (15 + 5)  = 0.75 (75%) =>  Meaning: Out of all actual spam emails, the model correctly found 75%.
"""


# Model 1 metrics
model1_tp = 50
model1_fp = 10
model1_fn = 5

model1_precision = model1_tp / (model1_tp + model1_fp)
model1_recall = model1_tp / (model1_tp + model1_fn)


# Model 2 metrics
model2_tp = 45
model2_fp = 5
model2_fn = 10

model2_precision = model2_tp / (model2_tp + model2_fp)
model2_recall = model2_tp / (model2_tp + model2_fn)

precision_comparison_result = model1_precision > model2_precision
recall_comparison_result = model1_recall > model2_recall

print(f"Model 1 Precision: {model1_precision:.2f}")
print(f"Model 1 Recall: {model1_recall:.2f}")

print(f"Model 2 Precision: {model2_precision:.2f}")
print(f"Model 2 Recall: {model2_recall:.2f}")

print(f"Is Model 1 precision higher than Model 2: {precision_comparison_result}")
print(f"Is Model 1 recall higher than Model 2: {recall_comparison_result}")
