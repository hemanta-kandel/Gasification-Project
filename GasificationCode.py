import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt   

# Reading the file 
df = pd.read_csv("Gasification Dataset.csv", sep=';')

print(df.columns.tolist())

average_temp = df['Temperature'].mean()
average_process_temp = df['ProcessTemperature'].mean()
average_agentflow = df['AgentFlow'].mean()
average_CatalystRatio = df['CatalystRatio'].mean()
average_CarbonMonoxide = df['CarbonMonoxide'].mean()
average_CarbonDioxide = df['CarbonDioxide'].mean()
average_methane = df['Methane'].mean()
average_oxygen = df['Oxygen'].mean()
average_Hydrogen = df['Hydrogen'].mean()
average_ColorificValue = df['CalorificValue'].mean()


data_points = [
average_temp, 
average_process_temp, 
average_agentflow, 
average_CatalystRatio, 
average_CarbonMonoxide, 
average_methane, 
average_oxygen, 
average_Hydrogen, 
average_ColorificValue,
average_CarbonDioxide
]


    # 2. Create a matching list of string labels for your legend/chart  

slice_labels = [
    'Temp', 
    'Process Temp', 
    'Agent Flow', 
    'Catalyst Ratio', 
    'Carbon Monoxide', 
    'Methane', 
    'Oxygen', 
    'Hydrogen', 
    'Colorific Value',
    'CarbonDioxide'
]

    
    # 3. Pass the unified data list and label list into the function

plt.figure(figsize=(8, 8))
plt.pie(data_points, labels=slice_labels, autopct='%1.1f%%', startangle=140)
plt.title('Process Parameters Distribution')
plt.show()


# Displaying the info of the dataset
print("--------------- Information About the Dataset -----------------------")

print(df.head()) # First five data printing
print(df.describe()) # Describing the Dataset
print(f"The Average Temperature : {average_temp} \n. The Average Process Temperature : {average_process_temp} \n")
print(f"The average Hydrogen : {average_Hydrogen} \n The average Calorific Value : {average_ColorificValue} \n ")
print(f"The average CarbonMonoxide amount : {average_CarbonMonoxide} \n The average Carbondioxide amount : {average_CarbonDioxide} \n")
print(f"The average Methane : {average_methane} \n The average Oxygen : {average_oxygen} \n")
print(f"The Average agentflow : {average_agentflow} \n The average CatalystRatio : {average_CatalystRatio} \n ")

print('---------------------------------------------------------------------- ')

