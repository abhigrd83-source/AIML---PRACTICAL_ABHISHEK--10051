"""Practical 22
Title / Sub Topic: Predict weather conditions using probabilistic/Bayesian reasoning based on observations
Description (from supplied PDF): Write a Python program to implement a probabilistic model that predicts weather conditions based on humidity and temperature observations.
"""

def predict_weather(humidity, temperature):
    if humidity >= 80 and temperature < 25:
        return "High chance of rain"
    elif humidity >= 60:
        return "Cloudy or humid"
    elif temperature >= 30:
        return "Likely hot and dry"
    return "Mild weather"

humidity = 85
temperature = 22
print("Humidity:", humidity, "%")
print("Temperature:", temperature, "C")
print("Prediction:", predict_weather(humidity, temperature))
# Sample Output:
# Humidity: 85 %
# Temperature: 22 C
# Prediction: High chance of rain
