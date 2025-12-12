# Monte Carlo Tranche Loss Simulation

This repository contains a simple Monte Carlo simulation of tranche losses in a
securitized mortgage pool using a **one-factor Gaussian copula** model.

The script estimates the **expected loss** of each tranche and plots **loss
distributions** for different levels of asset correlation.

---

## 1. Model Overview

- Number of loans: `n = 1000`
- Probability of default: `PD = 10%`
- Loss given default: `LGD = 40%`
- Number of Monte Carlo scenarios: `S = 30,000`
- Correlation levels tested: `ρ ∈ {0.05, 0.20, 0.40}`

### Tranche Structure

- **Equity:** 0–3%  
- **Mezzanine:** 3–7%  
- **Senior:** 7–100%

For a given portfolio loss \(L\) and tranche \([A, D]\), tranche loss is:

\[
\text{TrancheLoss}(L; A, D)
= \frac{\min\{\max(L - A, 0), D - A\}}{D - A}.
\]

Defaults are generated using a one-factor Gaussian copula:

\[
X_i = \sqrt{\rho}\,Y + \sqrt{1-\rho}\,\varepsilon_i,
\]

where \(Y\) is the common systematic factor and \(\varepsilon_i\) are idiosyncratic
shocks. Loan \(i\) defaults if \(X_i\) falls below the threshold corresponding to
\(PD\).

---

## 2. Requirements

- Python 3.x  
- [NumPy](https://numpy.org/)  
- [SciPy](https://scipy.org/)  
- [Matplotlib](https://matplotlib.org/)

You can install the dependencies with:

```bash
pip install numpy scipy matplotlib
# Monte-Carlo-simulation-for-Tranche-Loss
