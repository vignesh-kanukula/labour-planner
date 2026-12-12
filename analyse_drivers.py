import csv
with open('data/drivers_need.csv') as file:
    rows = list(csv.DictReader(file))
total = sum(int(r["count"]) for r in rows)
peak = max(int(r["count"]) for r in rows)
total_drivers = total / 40
print("Weekly driver-hours needed:", total)
print("Peak drivers at one time:", peak)
print("Total drivers needed:", total_drivers)

# "Driver hours alone suggest ~13 full-time drivers, 
# but the Friday evening peak needs 15 at once, 
# so the roster must be built around the peak, 
# not the weekly total."