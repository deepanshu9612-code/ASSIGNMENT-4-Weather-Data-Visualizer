# NAME= DEEPANHU CHAUHAN
# ROLLNO= 2501420004
# BTECH DS

import pandas as pd
import numbers as np

# Replace 'your_weather_data.csv' with the actual filename
file_path = 'your_weather_data.csv'
df = pd.read_csv(file_path)

# Display the first few rows and column information
print(df.head())
print(df.info())

# Perform basic cleaning:
# 1. Convert 'DATE' column to datetime objects
df['DATE'] = pd.to_datetime(df['DATE'])

# 2. Handle Missing Data: Fill missing numerical values with the mean of their column
# Common weather columns include TMAX (Max Temp), TMIN (Min Temp), PRCP (Precipitation)
for col in ['TMAX', 'TMIN', 'PRCP']:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].mean())

# 3. Drop rows with missing essential data if necessary (e.g., if a date has no station ID)
df.dropna(subset=['STATION'], inplace=True)
# Calculate average monthly maximum temperature
df['Month'] = df['DATE'].dt.month
monthly_avg_max_temp = df.groupby('Month')['TMAX'].mean()

# Calculate total annual precipitation
df['Year'] = df['DATE'].dt.year
annual_precip = df.groupby('Year')['PRCP'].sum()

# Use numpy for statistical analysis (e.g., standard deviation of TMIN)
std_dev_min_temp = np.std(df['TMIN'])

print("\nMonthly Average Max Temps:\n", monthly_avg_max_temp)
print("\nAnnual Precipitation:\n", annual_precip)
print(f"\nStandard Deviation of Min Temp: {std_dev_min_temp:.2f}")
import matplotlib.pyplot as plt
# Set a consistent style for better visuals
plt.style.use('seaborn-v0_8-darkgrid')
# Visualization 1: Line plot for average monthly max temperature
plt.figure(figsize=(10, 6))
monthly_avg_max_temp.plot(kind='line', marker='o', color='red')
plt.title('Average Monthly Maximum Temperature (C° or F° - based on your dataset unit)')
plt.xlabel('Month')
plt.ylabel('Temperature')
plt.xticks(range(1, 13), ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
plt.grid(True)
plt.savefig('avg_monthly_temp.png') # Save the plot as a file
plt.show()

# Visualization 2: Bar chart for annual precipitation
plt.figure(figsize=(10, 6))
annual_precip.plot(kind='bar', color='blue')
plt.title('Total Annual Precipitation (mm or inches)')
plt.xlabel('Year')
plt.ylabel('Precipitation')
plt.xticks(rotation=45)
plt.grid(axis='y')
plt.savefig('annual_precipitation.png') # Save the plot as a file
plt.show()