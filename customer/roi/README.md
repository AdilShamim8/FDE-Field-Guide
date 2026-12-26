# ROI and business-impact tools

The gap register (G1, G2) verified this repository had no calculator, no
business-case template, and no customer-facing report template. This module
adds them, wired to the [deployment economics chapter](../07-deployment-economics.md).

- [roi_calculator.py](roi_calculator.py) - sourced inputs, payback with a sensitivity band, honest refusal to predict
- [tests/test_roi_calculator.py](tests/test_roi_calculator.py) - arithmetic, sourcing discipline, and band behavior
- [Business case template](../templates/business-case-template.md) - the build/no-build decision document
- [Customer impact report template](../templates/customer-impact-report-template.md) - measured versus projected, never blended

Run: `python3 -m pytest customer/roi/tests/ -q` from the repository root, or
`python3 customer/roi/roi_calculator.py` for the worked Meridian scenario.
