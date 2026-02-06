import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np
def draw_plot():
    df = pd.read_csv("epa-sea-level.csv", 
                sep=",",
                header=0)
    # print(df.head(5))

    # Creating variables to store our x,y coordinates from database (for readability).
    x_1880 = df['Year']
    y_1880 = df['CSIRO Adjusted Sea Level']

    # Calculating line of best fit from year 1880.
    ling_1880 = linregress(x_1880, y_1880)

    # Calculate predicted rise from line of best fit starting at year 1880.
    x_pred = np.arange(1880, 2051)
    y_pred = ling_1880.intercept + ling_1880.slope*x_pred

    # Now considering data from 2000.
    df_2000 = df[df['Year'] >= 2000]
    # Creating variables to store our x,y coordinates from database from 2000.
    x_2000 = df_2000['Year']
    y_2000 = df_2000['CSIRO Adjusted Sea Level']

    ling_2000 = linregress(x_2000, y_2000)
    # Calculate predicted rise from line of best fit starting at year 2000.
    x_pred_2000 = np.arange(2000, 2051)
    y_pred = ling_2000.intercept + ling_2000.slope*x_pred_2000

    # Plotting scatter plot for full dataset.
    plt.scatter(x = x_1880, y = y_1880)
    # Plots linear regression predicted sealevel from 1880 to 2050.
    plt.plot(x_pred,ling_1880.intercept + ling_1880.slope*x_pred, 'r', label = "fitted line")
    # Plots linear regression predicted sealevel from 2000 to 2050.
    plt.plot(x_pred_2000,ling_2000.intercept + ling_2000.slope*x_pred_2000, 'r', label = "fitted line")
    # Labels:
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.savefig('sea_level_plot.png')
    return plt.gca()