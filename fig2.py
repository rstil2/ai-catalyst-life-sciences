import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

fig, ax = plt.subplots(figsize=(12, 6))  # Adjusted figure size for better spacing
ax.axis('off')

# Node positions (x, y)
nodes = {
    '💻 Target\nIdentification': (0.5, 0.9),
    '🧠 Generative AI\nDesign': (0.3, 0.6),
    '🖥️ In Silico\nScreening': (0.7, 0.6),
    '⚛️ Molecular\nDynamics': (0.3, 0.3),
    '🧪 Synthesis': (0.5, 0.3),
    '🔬 CRISPR\nValidation': (0.7, 0.3)
}

# Draw nodes with improved styling
for label, (x, y) in nodes.items():
    ax.text(x, y, label, ha='center', va='center',
            fontsize=10, linespacing=1.5,
            bbox=dict(boxstyle='round,pad=0.3', fc='#E6F3FF', ec='#2B506E', lw=1.5))

# Arrows with guaranteed visibility
arrows = [
    ((0.5, 0.85), (0.3, 0.65)),  # Target → Generative AI
    ((0.5, 0.85), (0.7, 0.65)),  # Target → In Silico Screening
    ((0.3, 0.55), (0.3, 0.35)),  # Generative AI → Molecular Dynamics
    ((0.7, 0.55), (0.7, 0.35)),  # In Silico Screening → CRISPR Validation
    ((0.3, 0.25), (0.5, 0.25)),  # Molecular Dynamics → Synthesis
    ((0.5, 0.25), (0.7, 0.25))   # Synthesis → CRISPR Validation
]

for (x1, y1), (x2, y2) in arrows:
    arrow = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle='-|>', lw=2.5, color='#2ca02c', mutation_scale=25  # Thicker, greener arrows
    )
    ax.add_artist(arrow)

plt.tight_layout()  # Ensure no clipping
plt.savefig('figure2_final_arrows.png', dpi=600, bbox_inches='tight')
plt.show()