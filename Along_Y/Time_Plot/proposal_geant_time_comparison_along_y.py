# Time comparison plot for Proposal and Geant4 
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['figure.figsize'] = (8, 6)
plt.rcParams['font.size'] = 14
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['axes.labelsize'] = 16


X = ["3 GeV", "7 GeV", "10 GeV", "40 GeV"]
geant_time = [189.7, 378.2, 561.2, 4046.3]
proposal_time_with_IT = [46.4, 46.3, 46.3, 46.4]
proposal_time_without_IT = [1.3, 1.3, 1.3, 1.3]


X_axis = np.arange(len(X))


plt.bar(X_axis - 0.3, geant_time, width = 0.3, edgecolor = "black", label = 'geant_time')
plt.bar(X_axis, proposal_time_with_IT, width = 0.3, edgecolor = "black", label = 'proposal_time_with_Interpolation_Table_creation_time')
plt.bar(X_axis + 0.3, proposal_time_without_IT, width = 0.3, edgecolor = "black", label = 'proposal_time_without_Interpolation_Table_creation_time')


plt.yscale('log')


plt.xticks(X_axis, X)
plt.xlabel("Particle Energy", fontsize=16)
plt.ylabel("Real Time (s)", fontsize=16)
plt.title("Execution Time Comparison: GEANT vs PROPOSAL", fontsize=20)
plt.legend()
plt.show()
