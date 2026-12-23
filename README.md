# Store Labour Planner
A Python tool that compares store staffing with hourly demand, using made-up data based on a real store's layout.
## The Problem
My store often struggled to hit its targets. One main reason: the roster wasn't adjusted to demand. Staff were planned to targets, not to when customers actually order.
## The data
Made-up data modelled on my store's layout and staffing patterns. The numbers come from my experience, not from store systems.

## What I found so far
1. store requires around 522 driver-hours based on these store requires 13 full time drivers but friday 5-8pm peak needs 15 at once -- store plans around the peak, not total hours required.

2. instore roster peaks at 8 staff per hour on saturday 6-8pm

3. I compared instore staff on the roster with my estimate of staff needed, for every hour of the week (125 hours). The roster is exactly right for 96 hours, over-staffed for 4 and short for 25 (44 staff-hours short in total).

   Thursday to Saturday account for 18 of the 25 short hours. The worst gaps are Friday and Saturday evenings, around the time several shifts finish at 9pm. Saturday 9–11pm is short by 4 people.

4. I tested a fix: moving 2 Friday and 2 Saturday shifts from      17:00–21:00 to 18:00–22:00. The store was still short for 25 hours. The gap only moved: Friday 9pm improved, but Friday 5pm got worse (from -2 to -4), and Saturday 10pm stayed at -4.

   The reason is capacity, not timing. On Friday from 5pm to 10pm the store needs 38 staff-hours but only 28 are rostered, before and after the change. Moving shifts cannot fix that; only adding hours can.

5. I tested adding one extra 17:00–23:00 shift on Friday and on Saturday (12 extra hours a week).
Short hours fell from 25 to 22, and staff-hours short from 44 to 35.
Cost: €180 a week (€9,360 a year). Only 9 of the 12 new hours landed in short hours; the other 3 went into hours that were already fully staffed, so over-staffed hours rose from 4 to 7. That works out at about €20 per useful staff-hour, against a €15 hourly rate.
It doesn't fix the worst hours: Saturday 9–11pm is still short by 3, because one extra person can't close a gap of 4. Thursday 9pm (-3) isn't touched at all.

Next step: test a shorter shift timed to the worst hours (for example 19:00–23:00), to cut the wasted hours and lower the cost per useful hour.
## How it works
All data is made up. Each script reads CSV files from `data/` and writes its result back there.

**1. Create the data**
- `make_staff.py` → `staff.csv`: 28 staff with role, level and hourly rate
- `make_shifts.py` → `shift_patterns.csv`: the weekly instore roster (45 shifts)
- `make_instore_need.py` → `instore_need.csv`: instore staff needed for each hour
- `make_driver.py` → `drivers_need.csv`: drivers needed for each hour

**2. Analyse**
- `analyse_drivers.py`: weekly driver-hours (522), the peak (15 at once) and how many full-time drivers that equals
- `sql_drivers.py`: the same driver questions in SQL (SQLite)
- `instore_coverage.py` → `instore_coverage.csv`: turns the roster into staff on shift for every hour (shifts after midnight are counted correctly)
- `compare_instore.py`: compares staff on shift with staff needed for every hour → short / exact / over, total staff-hours short, and the worst hours

**3. Test fixes**
Each fix is a separate copy of the roster; the original is never changed.
- `shift_patterns_fix.csv`: fix 1, two Friday and two Saturday shifts moved later
- `shift_patterns_fix2.csv`: fix 2, one extra 17:00–23:00 shift on Friday and Saturday

To run a fix, set `SCENARIO` (`''`, `'_fix'` or `'_fix2'`) and run, in this order:

    python instore_coverage.py
    python compare_instore.py

Always rerun `instore_coverage.py` first. `compare_instore.py` reads its output, so skipping it gives you the old numbers.

## Tools
Python (csv), SQLite, Git
## Next steps
1. planning rosters as per hourly pizzas and deliveries target.
2. adjusting shifts according to demand 
3. watching labour cost per day and ajusting according to demand 