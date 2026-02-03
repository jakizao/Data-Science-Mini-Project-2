import pandas as pd
import os
import matplotlib.pyplot as plt
from fingers_erp import calc_mean_erp, plot_erp

output_dir = 'Resulting_Figure'
os.makedirs(output_dir, exist_ok=True)

trials = pd.read_csv('Raw_data/events_file_ordered.csv')
ecog = pd.read_csv('Raw_data/brain_data_channel_one.csv')

# Processing
erp_matrix = calc_mean_erp(trials, ecog)
print(f"Matrix Shape: {erp_matrix.shape}") 

# Plotting & Saving 
plot_erp(erp_matrix)
save_path = os.path.join(output_dir, 'erp_plot_channel_one.png')

plt.savefig(save_path)
print(f"Success: Figure saved to {save_path}")

# Pop up 
plt.show()