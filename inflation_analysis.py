
import matplotlib.pyplot as plt

# Inflation Analysis Project
# Example CPI data (illustrative, not actual country data)

years = [2019, 2020, 2021, 2022, 2023, 2024, 2025]

cpi = [100, 104, 110, 119, 126, 132, 138]

inflation_rates = []

# Calculate annual inflation
for i in range(1, len(cpi)):
    rate = ((cpi[i] - cpi[i-1]) / cpi[i-1]) * 100
    inflation_rates.append(rate)

print("INFLATION ANALYSIS REPORT")
print("-------------------------")

for i in range(len(inflation_rates)):
    print(
        years[i+1],
        "Inflation Rate:",
        round(inflation_rates[i], 2),
        "%"
    )

# Average inflation
average = sum(inflation_rates) / len(inflation_rates)

print("\nAverage Inflation:", round(average, 2), "%")

# Plot CPI
plt.figure(figsize=(10, 5))
plt.plot(years, cpi, marker="o", label="Consumer Price Index")
plt.title("Consumer Price Index Trend")
plt.xlabel("Year")
plt.ylabel("CPI")
plt.grid()
plt.legend()
plt.savefig("cpi_trend.png")
plt.show()

# Plot inflation rates
plt.figure(figsize=(10, 5))
plt.bar(years[1:], inflation_rates)
plt.title("Annual Inflation Rate")
plt.xlabel("Year")
plt.ylabel("Inflation (%)")
plt.grid(axis="y")
plt.savefig("inflation_rates.png")
plt.show()
