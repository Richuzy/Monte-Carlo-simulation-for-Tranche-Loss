import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

# Model Parameters
n = 1000                  
PD = 0.10                 
LGD = 0.40                
S = 30000                 
rhos = [0.05, 0.20, 0.40] 

tranches = {
    "Equity (0-3%)":   (0.00, 0.03),
    "Mezz (3-7%)":     (0.03, 0.07),
    "Senior (7-100%)": (0.07, 1.00)
}

# Precompute default threshold
c = norm.ppf(PD)

# Simulation Function (modified to return losses)
def simulate_losses_and_distributions(rho):
    tranche_loss_sum = {name: 0.0 for name in tranches}
    tranche_loss_list = {name: [] for name in tranches}
    
    for _ in range(S):
        Y = np.random.normal()
        eps = np.random.normal(size=n)
        X = np.sqrt(rho) * Y + np.sqrt(1 - rho) * eps
        
        defaults = (X < c).astype(int)
        L = defaults.mean() * LGD  # portfolio loss
        
        # Compute tranche losses
        for name, (A, D) in tranches.items():
            TL = min(max(L - A, 0), D - A) / (D - A)
            tranche_loss_sum[name] += TL
            tranche_loss_list[name].append(TL)
    
    avg_losses = {name: tranche_loss_sum[name] / S for name in tranche_loss_sum}
    return avg_losses, tranche_loss_list

# Run and Plot Distributions
results = {}
all_distributions = {}

for rho in rhos:
    avg, dist = simulate_losses_and_distributions(rho)
    results[rho] = avg
    all_distributions[rho] = dist

    # ---- Plot Loss Distribution per Tranche ----
    plt.figure(figsize=(14, 4))
    plt.suptitle(f"Tranche Loss Distributions (Correlation = {rho})", fontsize=14)

    for idx, (name, data) in enumerate(dist.items()):
        plt.subplot(1, 3, idx + 1)
        plt.hist(data, bins=50, color='skyblue', edgecolor='black')
        plt.title(name)
        plt.xlabel("Loss")
        plt.ylabel("Frequency")

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()

# Display Expected Loss Results
for rho in rhos:
    print(f"\nCorrelation rho = {rho}")
    for name in tranches:
        print(f"  {name}: Expected Loss = {results[rho][name]:.4f}")
