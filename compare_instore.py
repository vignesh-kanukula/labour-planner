import csv

need = {}
with open('data/instore_need.csv') as file:
    for row in csv.DictReader(file):
        key = (row['day'], int(row['hour']))
        need[key] = int(row['count'])

on_shift = {}
with open('data/instore_coverage.csv') as file:
    for row in csv.DictReader(file):
        key = (row['day'], int(row['hour']))
        on_shift[key] = int(row['count'])

print(need[('Saturday', 22)])      # predict: 7
print(on_shift[('Saturday', 22)])  # predict: 3

# -4
#  -1
# 0

gaps = {}
for key in need:
   needed = need[key]
   staffed = on_shift[key]
   staffed = on_shift.get(key,0)
   gaps[key] = staffed - needed

print(gaps[('Saturday', 22)]) # -4
print(gaps[('Friday', 18)])# -1

worst = min(gaps, key=gaps.get)
print("Most under-staffed:", worst, gaps[worst])

# 2. count under / equal / over
under = 0
equal = 0
over = 0
for key in gaps:
    gap = gaps[key]
    if gap < 0:
        under += 1
    elif gap == 0:
        equal += 1
    else:
        over += 1
print("Under:", under, "Equal:", equal, "Over:", over)

# 3. over-staffed hours per day
over_by_day = {}
for key in gaps:
    day = key[0]          # key is (day, hour), so key[0] is the day
    if gaps[key] > 0:
        if day in over_by_day:
            over_by_day[day] +=1 
        else:
            over_by_day[day] = 1
print(over_by_day)

# check my Friday 21 prediction
print("Friday 21 gap:", gaps[('Friday', 21)])


under_by_day = {}
for key in gaps:
    day = key[0]
    if gaps[key] < 0:              # only under-staffed hours
        if day in under_by_day:    # ← indented inside the if
            under_by_day[day] += 1
        else:
            under_by_day[day] = 1
print(under_by_day)
