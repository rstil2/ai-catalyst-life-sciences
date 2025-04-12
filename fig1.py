import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# --------------------------------------
# Create a 1x2 subplot grid (Panel A and B)
# --------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6), gridspec_kw={'width_ratios': [2, 1]})
sns.set_theme(style="whitegrid", font_scale=1.2)
plt.rcParams['font.family'] = 'Arial'

# --------------------------------------
# Panel A: Bar Chart (Accuracy Comparison)
# --------------------------------------
data = {
    'Population': ['European', 'African', 'Indigenous'] * 2,
    'Model': ['DeepVariant']*3 + ['Fairness-Aware Octopus']*3,
    'Accuracy': [0.99, 0.72, 0.68, 0.98, 0.89, 0.85],
    'SEM': [0.01, 0.03, 0.04, 0.01, 0.02, 0.03]
}
df = pd.DataFrame(data)

# Plot bars with error bars
sns.barplot(
    x='Population',
    y='Accuracy',
    hue='Model',
    data=df,
    palette={"DeepVariant": "#1f77b4", "Fairness-Aware Octopus": "#ff7f0e"},
    ax=ax1,
    capsize=0.1,
    edgecolor='black',
    linewidth=1.5
)

ax1.set_ylim(0, 1.1)
ax1.set_ylabel('Accuracy (F1 Score)', fontweight='bold', fontsize=12)
ax1.set_xlabel('Population', fontweight='bold', fontsize=12)
ax1.set_title('a', loc='left', fontsize=14, fontweight='bold')  # Panel label
ax1.legend().remove()  # Move legend to Panel B

# Add significance stars
ax1.text(0, 0.75, '***', ha='center', va='bottom', color='black', fontsize=14)  # African
ax1.text(1, 0.88, '***', ha='center', va='bottom', color='black', fontsize=14)   # Indigenous

# --------------------------------------
# Panel B: Heatmap (Performance Gains)
# --------------------------------------
improvement = np.array([
    [0.99, 0.98],  # European
    [0.72, 0.89],   # African
    [0.68, 0.85]    # Indigenous
])

sns.heatmap(
    improvement,
    annot=True,
    fmt=".2f",
    cmap="YlGnBu",
    cbar=False,
    ax=ax2,
    linewidths=1,
    linecolor='black',
    annot_kws={'fontsize': 12},
    yticklabels=['European', 'African', 'Indigenous'],
    xticklabels=['DeepVariant', 'Fairness-Aware']
)

ax2.set_title('b', loc='left', fontsize=14, fontweight='bold')  # Panel label
ax2.set_xlabel('Model', fontweight='bold', fontsize=12)
ax2.set_ylabel('Population', fontweight='bold', fontsize=12)

# --------------------------------------
# Add Legend and Adjust Layout
# --------------------------------------
handles, labels = ax1.get_legend_handles_labels()
fig.legend(handles, labels, loc='lower center', ncol=2, bbox_to_anchor=(0.5, -0.1), frameon=False)

plt.tight_layout()
plt.savefig('figure1_final.png', dpi=600, bbox_inches='tight')
plt.show()
