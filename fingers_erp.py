import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns



def calc_mean_erp(trial_points, ecog_data):
    # ensure nothing is saved as float
    trial_points = trial_points.astype(int)

    # empty dictionary to store the trial data for the correct finger
    finger_trials = {1: [], 2: [], 3: [], 4: [], 5: []}

    fingers_erp_mean =  np.zeros((5,1201))

    # loop through all the trials 
    for row in trial_points.values: 
        # each trial is stored now as an nd array 
        starting_point = row[0]
        peaking_point = row[1]
        finger = row[2]

        # obervation period is 200 ms before and up to 1000 ms after so window is [t - 200: t+ 1001]
        starting_index = starting_point - 200 
        end_index = starting_point + 1001 

        # taking the corresponding brain activity

        trial_data = ecog_data.iloc[starting_index: end_index].to_numpy().flatten()

        if len(trial_data) == 1201:
            finger_trials[finger].append(trial_data) #append the flattened vector to the corresponding matrix
        else: 
            print(f"Incorrect trial length for starting point: {starting_point}")
    # all trials should be flattened and in the matrix corresponding the the moved finger (key)

    for finger in range(1,6):
        mean_erp = np.mean(finger_trials[finger], axis=0)
        fingers_erp_mean[finger - 1,:] = mean_erp

    return fingers_erp_mean

## seperate plotting function 

def plot_erp(erp_matrix, window_start=-200, window_end=1001):

    time_axis = np.linspace(window_start, window_end - 1, erp_matrix.shape[1])
    
    plt.figure(figsize=(10, 6))
    sns.set_theme(style="whitegrid")

    for finger_idx in range(5):
        sns.lineplot(x=time_axis, y=erp_matrix[finger_idx], label=f'Finger {finger_idx + 1}')

    plt.axvline(x=0, color='black', linestyle='--', label='Movement Onset')
    plt.title('Averaged Brain Response (ERP) per Finger')
    plt.xlabel('Time (ms)')
    plt.ylabel('Brain Signal (Voltage)')
    plt.legend()
    plt.tight_layout()
        





