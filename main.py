import math

consumption = float(input("Daily consumption (kWh): "))
power = float(input("Panel power (kW): "))
sun_hours = float(input("Sun hours per day: "))
efficiency = 0.8

per_panel = power * sun_hours * efficiency
panels = math.ceil(consumption / per_panel)

print(f"One panel: {per_panel:.2f} kWh/day")
print(f"Panels needed: {panels}")