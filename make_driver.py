import csv, os

# 1. 15+15+15+15+16+19+18 = 118
#  2.Friday,driver,17,15
#Friday,driver,18,15
#Friday,driver,19,15
#112

drivers_need = {
    "Monday":    {12:1,13:1,14:1,15:1,16:3,17:4,18:5,19:5,20:4,21:3,22:3,23:3,0:3,1:3,2:3,3:1},
    "Tuesday":   {12:1,13:1,14:1,15:1,16:2,17:4,18:5,19:5,20:4,21:3,22:3,23:3,0:3,1:3,2:3,3:1},
    "Wednesday": {12:1,13:1,14:1,15:2,16:4,17:5,18:5,19:6,20:5,21:3,22:3,23:3,0:3,1:3,2:3,3:1},
    "Thursday":  {12:2,13:2,14:2,15:2,16:3,17:5,18:6,19:6,20:4,21:4,22:4,23:4,0:5,1:5,2:5,3:2},
    "Friday":    {12:3,13:3,14:3,15:3,16:6,17:15,18:15,19:15,20:11,21:6,22:6,23:6,0:6,1:6,2:6,3:2},
    "Saturday":  {10:1,11:2,12:2,13:3,14:4,15:4,16:7,17:13,18:13,19:13,20:10,21:7,22:7,23:8,0:9,1:9,2:9,3:9,4:3},
    "Sunday":    {10:1,11:2,12:2,13:2,14:3,15:4,16:7,17:9,18:9,19:8,20:7,21:4,22:4,23:4,0:4,1:4,2:4,3:1,4:1},
}

shifts = []
for day in drivers_need:
    for hour , count in drivers_need[day].items():
        shifts.append({"day": day,  "hour": hour, "count": count})

os.makedirs("data", exist_ok=True)
with open('data/drivers_need.csv', 'w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["day","hour","count"])
    writer.writeheader()      
    writer.writerows(shifts)    

friday_total = sum(r["count"] for r in shifts if r["day"] == "Friday")
print("Rows written:", len(shifts))
print("Friday total drivers-hours:", friday_total)