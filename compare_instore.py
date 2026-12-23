import csv

SCENARIO = ''        # '' = original roster, '_fix' = fix 1, '_fix2' = fix 2

need = {}
with open('data/instore_need.csv') as file: 
    for row in csv.DictReader(file):
        key = (row['day'], int(row['hour']))
        need[key] = int(row['count'])

on_shift = {}
with open(f'data/instore_coverage{SCENARIO}.csv') as file:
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

total_short = -sum(g for g in gaps.values() if g < 0)
print(f'Staff-hours short: {total_short}')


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

# 5. Why does block 3 use on_shift.get(key, 0) but block 1 doesn't need .get at all?
#Block 1 writes into the dict: need[key] = 7. Writing never fails. If the key isn't there, Python simply creates it.
#Block 3 reads from the dict: "what's in on_shift for this key?" Reading a key that doesn't exist crashes.
#Why it might not exist: the loop goes through the keys of need. If an hour is in need but nobody is rostered then, that key isn't in on_shift. .get(key, 0) means "if it's missing, use 0".
#That's also why need[key] is safe inside the same loop: you're looping over need's own keys, so they're always there.

#Store version: writing a name on the roster always works. Looking up someone who isn't on the roster gives you nothing, so you need a default ("nobody there = 0").
# need = {} block → creates new dict from  instore need csv 
#on_shift = {} block → creates new dict from instore coverage csv 
#gaps = {} loop → loops over above 2 dicts and gives difference 
#worst = min(gaps, key=gaps.get) → gives highest gap beteen instore need and coverage 

print('Fri 17:', gaps[('Friday', 17)], 'Fri 21:', gaps[('Friday', 21)])
print('Sat 17:', gaps[('Saturday', 17)], 'Sat 21:', gaps[('Saturday', 21)], 'Sat 22:', gaps[('Saturday', 22)])

# Fix 2 predictions (written before running):
# 1. extra person actually fixes 2 hrs on friday and on saturday 3 
# 2. extra person fills  5 hours 
# 3. over staffed hours to reduce to 0
# 4. weekly cost could be 150 extra for 2 staff 
# Actual: short hours 25 → 22 (Fri 2, Sat 1), staff-hours short 44 → 35 (9 filled),
#         over rose 4 → 7, cost 12 h × €15 = €180/week