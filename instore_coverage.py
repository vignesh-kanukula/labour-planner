import csv

SCENARIO = ''        # '' = original roster, '_fix' = fix 1, '_fix2' = fix 2

# monday @20 3 inside , 2 closing staff comes in and one morning staff finishes and one is already in shift who will finsih at 9 
# saturday at 18 8 inside  
# staurday and at 18 8 staff is inside 
def hours_covered(start, end):
    if end > start:
        return list(range(start,end))
    else:
        return list(range(start,24)) + list(range(0,end))

with open(f'data/shift_patterns{SCENARIO}.csv') as file:
    shifts = list(csv.DictReader(file))

coverage = {}
for s in shifts:
    day = s['day']
    start = int(s['start'][:2])
    end = int(s['end'][:2])
    for hour in hours_covered(start,end):
        key = (day, hour)
        if key in coverage:
            coverage[key] += 1
        else:
            coverage[key] = 1

print(coverage[('Monday', 20)])     # you predicted 3
print(coverage[('Saturday', 18)])   # you predicted 8
print(coverage['Saturday', 19])
        

rows = [{"day": d, "hour": h, "count": n} for (d, h), n in coverage.items()]

with open(f'data/instore_coverage{SCENARIO}.csv', 'w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["day", "hour", "count"])
    writer.writeheader()
    writer.writerows(rows)
print("Rows written:", len(rows))