# Author: Maria Schreiner
# Assignments 2.5 
# December/January 2025


################################################## Peparatory steps ##################################################

# installing a library
# pip install openpyxl

# Importing libraries
import pandas as pd 
import numpy as np
import datetime as dt
import matplotlib.pyplot as plt
import openpyxl as xl


# Reading data from an .xlsx file
df = pd.read_excel("WeatherData.xlsx")
print(df)



############################################## Assignment implementation ##############################################


#### Creating an array ####


# Creating an array of AmbientAirHumidity[%]
humidity = np.array(df["AmbientAirHumidity[%]"])
print(humidity)


# Creating an array of Time[h]
time = np.array(df["Time[h]"])
print(time)


# Calculating the mean of humidity
mean_hum = np.mean(humidity)
print(mean_hum)  # The mean of humidity is 76.7623287671233


#--------------------------------------------------------------------------------------------------------------------


#### Creating a decision ####

if mean_hum <= 75:
    print("The humidity is below average.")
elif 75 < mean_hum < 78:
    print("The humidity is around average.")
else:
    print("The humidity is above average.")


#--------------------------------------------------------------------------------------------------------------------


#### Creating a loop ####

# Creating a loop for humidity
i = mean_hum
while i < 80:
    print(i)
    i = i + 1



#--------------------------------------------------------------------------------------------------------------------


#### Writing a function with an interface ####
   
today = dt.date(2025, 12, 22) # defining the value 'today' as 2025-12-22
print(today) # Test to see if todays date was defined correctly

tomorrow = today + dt.timedelta(days=1) # defining the value 'tomorrow' as 2025-12-23
print(tomorrow) # Test to see if tomorrows date was defined correctly

# The calculated mean_hum is assumed to also be todays mean humidity
    
def weather(mean_hum, today):
    print("On " + str(today) + " the mean humidity is " + str(mean_hum) + " degrees.")  # printing todays mean humidity
    return  mean_hum + 4 # changing the mean humidity for tomorrow by +4

new_hum = weather(mean_hum, today)
print("On " + str(tomorrow) + " the mean humidity will be " + str(new_hum) + " degrees.")


#--------------------------------------------------------------------------------------------------------------------


# Setting the color schema for the plot 
# where values < average = blue; values around average are red; and values > average are grey
colors = np.where(
    humidity < 75, "blue",
    np.where(
        (humidity >= 75) & (humidity <= 78),
        "red",
        "grey"
    )
)

# Creating a bar plot of humidity over time
plt.figure(figsize=(12, 6)) # making the figure wider
plt.bar(time, humidity, color=colors)
plt.xlabel("Time [h]")
plt.ylabel("Humidity [%]")
plt.title("Humidity over time")
plt.grid()
plt.savefig("humidity_over_time.png")
plt.show()




## Note: The implementation consists of 48 lines of code, excluding all #comments and empty lines. 



