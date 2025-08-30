# 📌 Python Challenge: Using Popular Libraries

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests

# ---------------------------
# 1. NumPy: Create array & calculate mean
# ---------------------------
numbers = np.arange(1, 11)  # numbers 1 to 10
mean_value = np.mean(numbers)
print("NumPy Array:", numbers)
print("Mean of numbers:", mean_value)

# ---------------------------
# 2. Pandas: Load dataset & summary statistics
# ---------------------------
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Age": [25, 30, 35, 40],
    "Score": [85, 90, 88, 95]
}
df = pd.DataFrame(data)
print("\nPandas DataFrame:")
print(df)
print("\nSummary Statistics:")
print(df.describe())

# ---------------------------
# 3. Requests: Fetch data from a public API
# ---------------------------
url = "https://api.coindesk.com/v1/bpi/currentprice.json"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    bitcoin_price = data["bpi"]["USD"]["rate"]
    print("\nBitcoin Price (USD):", bitcoin_price)
else:
    print("Failed to fetch data from API.")

# ---------------------------
# 4. Matplotlib: Simple line graph
# ---------------------------
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y, marker='o', linestyle='--', color='b')
plt.title("Simple Line Graph")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()
