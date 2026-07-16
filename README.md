# Fairness Drift Monitoring Framework

Responsible AI prototype for detecting fairness degradation when machine learning systems experience population changes.

Research problem:
How can fairness changes be monitored after deployment as data distributions evolve?

Methods:
- Baseline: Logistic Regression
- Improved: Fairness drift monitoring with disparity alerts

Metrics:
- Accuracy
- F1
- Demographic parity difference
- Equal opportunity difference
- Fairness drift score

Run:
pip install -r requirements.txt
python experiments/run_experiment.py

Research prototype only.
