import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --- 🚨 CRITICAL FIX: ABSOLUTE FILE PATH ---
# You must change 'YourUserName' to your actual Windows username (e.g., Indrajit)
# The 'r' before the string treats the backslashes correctly for Windows paths.
file_name = r"C:\Users\Indrajit\OneDrive\Desktop\Polymer_Graph_Project\Book2.xlsx - Sheet1.csv"

# Load the data
df = pd.read_csv(file_name)

# --- Data Loading and Cleaning ---
# Define clear column names, matching the final graph's variables
new_column_names = {
    df.columns[1]: 'Sample ID',
    df.columns[2]: 'Tensile Strength (Avg)',
    df.columns[3]: 'Tensile Strength (SD)',
    df.columns[4]: 'Elongation (Avg)',
    df.columns[5]: 'Elongation (SD)',
    df.columns[6]: 'Modulus (Avg)',
    df.columns[7]: 'Modulus (SD)'
}

# Rename columns and drop the first sequential "No." column
df_clean = df.rename(columns=new_column_names).drop(columns=[df.columns[0]])

# Clean data: ensures all Avg/SD columns are numeric
df_clean['Sample ID'] = df_clean['Sample ID'].str.strip()
for col in ['Tensile Strength (SD)', 'Elongation (SD)', 'Modulus (SD)', 'Elongation (Avg)', 'Modulus (Avg)']:
    if col in df_clean.columns and df_clean[col].dtype == 'object':
        df_clean[col] = df_clean[col].astype(str).str.replace(r'[^\d\.\-]', '', regex=True)
    if col in df_clean.columns:
        df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')

# --- Plotting Setup ---
fig, ax1 = plt.subplots(figsize=(8.5, 5))

# Use the 'Slightly Darker' Color Palette
colors = {
    'Tensile Strength': '#5B9AD9',
    'Elongation': '#E88E75',
    'Tensile Modulus': '#78C278'
}

# Define bar width and positions
bar_width = 0.25
indices = np.arange(len(df_clean['Sample ID']))
bar_positions = {
    'Tensile Strength': indices - bar_width,
    'Elongation': indices,
    'Tensile Modulus': indices + bar_width
}

# --- AXIS 1 (Left): Average Tensile Strength ---
rects1 = ax1.bar(
    bar_positions['Tensile Strength'],
    df_clean['Tensile Strength (Avg)'],
    bar_width,
    yerr=df_clean['Tensile Strength (SD)'], 
    capsize=4,
    color=colors['Tensile Strength'],
    edgecolor='black',
    linewidth=0.5,
    label='Tensile Strength (MPa)'
)
# Set Tensile Strength Y-axis to 0 to 21
ax1.set_ylim(0, 21)
ax1.set_yticks([0, 3, 6, 9, 12, 15, 18, 21])
ax1.set_ylabel('Average Tensile Strength ( MPa )', fontsize=10, color=colors['Tensile Strength'], labelpad=10)
ax1.tick_params(axis='y', colors=colors['Tensile Strength'])
ax1.spines['left'].set_color(colors['Tensile Strength'])
ax1.yaxis.grid(True, linestyle='--', alpha=0.4)


# --- AXIS 2 (Right, Default Position): Average Tensile Modulus ---
ax2 = ax1.twinx()

rects2 = ax2.bar(
    bar_positions['Tensile Modulus'],
    df_clean['Modulus (Avg)'],
    bar_width,
    yerr=df_clean['Modulus (SD)'],
    capsize=4,
    color=colors['Tensile Modulus'],
    edgecolor='black',
    linewidth=0.5,
    label='Tensile Modulus (MPa)'
)
# Set Tensile Modulus Y-axis to 0 to 350
ax2.set_ylim(0, 350)
ax2.set_yticks(np.arange(0, 351, 50)) 
ax2.set_ylabel('Average Tensile Modulus ( MPa )', fontsize=10, color=colors['Tensile Modulus'], labelpad=10)
ax2.tick_params(axis='y', colors=colors['Tensile Modulus'])
ax2.spines['right'].set_color(colors['Tensile Modulus'])


# --- AXIS 3 (Right, Offset Position): Average Elongation at Break ---
ax3 = ax1.twinx()
ax3.spines["right"].set_position(("axes", 1.15))
ax3.spines["right"].set_visible(True)

rects3 = ax3.bar(
    bar_positions['Elongation'],
    df_clean['Elongation (Avg)'],
    bar_width,
    yerr=df_clean['Elongation (SD)'],
    capsize=4,
    color=colors['Elongation'],
    edgecolor='black',
    linewidth=0.5,
    label='Elongation at Break (%)'
)
# Elongation Y-limit set to 7.0
ax3.set_ylim(0, 7.0)
ax3.set_yticks([0, 1, 2, 3, 4, 5, 6, 7])
ax3.set_ylabel('Average Elongation at Break ( % )', fontsize=10, color=colors['Elongation'], labelpad=10)
ax3.tick_params(axis='y', colors=colors['Elongation'])
ax3.spines['right'].set_color(colors['Elongation'])


# --- Final Chart Styling and Saving ---
ax1.set_xticks(indices)
ax1.set_xticklabels(df_clean['Sample ID'])
ax1.set_xlabel('Sample ID', fontsize=10, labelpad=15)

lines = [rects1, rects3, rects2]
labels = ['Average Tensile Strength (MPa)', 'Average Elongation at Break (%)', 'Average Tensile Modulus (MPa)']
ax1.legend(lines, labels, loc='lower center', bbox_to_anchor=(0.5, 1.18), ncol=3, fontsize=9, handlelength=1.0) 

# Output file will still be saved to the working directory, regardless of the input path
output_filename = 'combined_properties_fixed_ylims_300dpi.png'
plt.tight_layout(rect=[0, 0, 1, 1])
plt.savefig(output_filename, dpi=300, bbox_inches='tight')
plt.close(fig)