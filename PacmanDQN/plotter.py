import csv
import matplotlib.pyplot as plt
import numpy as np
from pandas import *
 

 


files = ['b1d0.csv', 'b2d0.csv', 'b1d5.csv',  'b2d5.csv', 'b1d8.csv',  'b2d8.csv']
colors = ["blue", "red", "yellow", "green", "orange", "cyan"]


for i in range(len(files)):

    data = read_csv(f"./saves/{files[i]}")

    x = data['metric'].tolist()
    y = data['time'].tolist()


    plt.scatter(x, y, color = colors[i])


plt.xlabel("Completion (%)")
plt.ylabel("Time (s)")
plt.title("Time vs. Completion for Agent B")
plt.grid()
plt.show()