import csv
import os

staff = [
    {"staff_id": "S01", "name": "Catherine", "role": "manager", "level": "store_manager", "hourly_rate": 20.50},
    {"staff_id": "S02", "name": "Andy",      "role": "manager", "level": "deputy",        "hourly_rate": 18.50},
    {"staff_id": "S03", "name": "Rudy",      "role": "manager", "level": "band3",         "hourly_rate": 17.50},
    {"staff_id": "S04", "name": "Monica",    "role": "manager", "level": "band2",         "hourly_rate": 16.50},
    {"staff_id": "S05", "name": "Selena",    "role": "manager", "level": "band2",         "hourly_rate": 16.00},
    {"staff_id": "S06", "name": "David",     "role": "instore", "level": "experienced",   "hourly_rate": 15.00},
    {"staff_id": "S07", "name": "Tim",       "role": "instore", "level": "experienced",   "hourly_rate": 15.00},
    {"staff_id": "S08", "name": "George",    "role": "instore", "level": "beginner",      "hourly_rate": 14.15},
    {"staff_id": "S09", "name": "Ella",      "role": "instore", "level": "beginner",      "hourly_rate": 14.15},
    {"staff_id": "S10", "name": "Judy",      "role": "instore", "level": "beginner",      "hourly_rate": 14.15},
]

driver_names = ["Liam", "Noah", "Ciara", "Sean", "Aisha", "Tomas", "Niamh", "Ravi", "Conor",
                "Maria", "Jack", "Priya", "Oisin", "Lucas", "Sofia", "Darragh", "Amir", "Grace"]

for i, name in enumerate(driver_names):        # i = 0, 1, 2 ... 17
    n = i + 11                                 # 11, 12 ... 28
    staff.append({"staff_id": f"S{n:02d}", "name": name,
                  "role": "driver", "level": "driver", "hourly_rate": 14.15})
    
os.makedirs("data", exist_ok=True) 
with open("data/staff.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["staff_id", "name", "role","level", "hourly_rate"])
    writer.writeheader()      
    writer.writerows(staff)    

print(f'Staff written: {len(staff)}')
print(f'avg rate: {sum(s['hourly_rate'] for s in staff )/ len(staff):.2f}')
