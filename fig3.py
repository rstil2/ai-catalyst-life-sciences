import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

# Create figure and axis
fig, ax = plt.subplots(figsize=(12, 6))
ax.axis('off')

# Define nodes (Main processing steps)
nodes = {
    '🔢 Classical\nPreprocessing': (0.1, 0.7),
    '⚛️ Quantum\nCircuit': (0.5, 0.7),
    '🧮 Hybrid\nOptimization': (0.9, 0.7),

    # Platforms below main steps
    '🧬 (Rosetta)': (0.1, 0.6),
    '💻 (IBM Quantum)': (0.5, 0.6),
    '🔗 (TensorFlow Quantum)': (0.9, 0.6),

    # Lower-level processing steps
    '📂 Initial\nStructure': (0.1, 0.4),
    '🌀 Qubit\nEncoding': (0.5, 0.4),
    '🔍 Refined\nStructure': (0.9, 0.4)
}

# Draw nodes with improved styling
for label, (x, y) in nodes.items():
    # Different colors for different levels
    color = "#d62728" if 'Preprocessing' in label else "#1f77b4" if 'Circuit' in label else "#2ca02c"

    # Apply a background only to the main nodes and lower processing steps
    if "Rosetta" in label or "IBM Quantum" in label or "TensorFlow Quantum" in label:
        fontsize, weight = 11, 'bold'  # Smaller, no background for platforms
    else:
        fontsize, weight = 12, 'normal'

    ax.text(x, y, label, ha='center', va='center',
            bbox=dict(boxstyle="round,pad=0.3", fc=color, ec="black", lw=2) if weight == 'normal' else None,
            fontsize=fontsize, color='white' if weight == 'normal' else 'black', fontweight=weight)

# Define horizontal arrows for main workflow
main_arrows = [
    ('🔢 Classical\nPreprocessing', '⚛️ Quantum\nCircuit'),
    ('⚛️ Quantum\nCircuit', '🧮 Hybrid\nOptimization')
]

# Define vertical arrows for platform connections
platform_arrows = [
    ('🔢 Classical\nPreprocessing', '🧬 (Rosetta)'),
    ('⚛️ Quantum\nCircuit', '💻 (IBM Quantum)'),
    ('🧮 Hybrid\nOptimization', '🔗 (TensorFlow Quantum)')
]

# Define vertical arrows for lower processing steps
process_arrows = [
    ('🧬 (Rosetta)', '📂 Initial\nStructure'),
    ('💻 (IBM Quantum)', '🌀 Qubit\nEncoding'),
    ('🔗 (TensorFlow Quantum)', '🔍 Refined\nStructure')
]

# Draw arrows
for start, end in main_arrows + platform_arrows + process_arrows:
    (x1, y1), (x2, y2) = nodes[start], nodes[end]
    arrow = FancyArrowPatch((x1, y1 - 0.03), (x2, y2 + 0.03),
                            arrowstyle='->', lw=2, color='black')
    ax.add_artist(arrow)

# Save and show figure
plt.savefig('figure3_final.png', dpi=600, bbox_inches='tight')
plt.show()