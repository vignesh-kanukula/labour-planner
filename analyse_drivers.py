import csv
with open('data/drivers_need.csv') as file:
    rows = list(csv.DictReader(file))
total = sum(int(r["count"]) for r in rows)
peak = max(int(r["count"]) for r in rows)
total_drivers = total / 40
print("Weekly driver-hours needed:", total)
print("Peak drivers at one time:", peak)
print("Total drivers needed:", total_drivers)
    