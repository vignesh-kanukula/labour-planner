# Store Labour Planner
A Python tool that compares store staffing with hourly demand, using made-up data based on a real store's layout.
## The Problem
My store often struggled to hit its targets. One main reason: the roster wasn't adjusted to demand. Staff were planned to targets, not to when customers actually order.
## The data
Made-up data modelled on my store's layout and staffing patterns. The numbers come from my experience, not from store systems.

## What I found so far
1. store requires around 522driver hours based on these store requires 13 full time drivers but friday 5-8pm peak needs more than 15 at once -- store plans around the peak, not total hours required.

2. instore roster peaks at 8 staff per hour on saturday 6-8pm

3. I compared instore staff on the roster with my estimate of staff needed, for every hour of the week (125 hours). The roster is exactly right for 96 hours, over-staffed for 4 and short for 25.

   Thursday to Saturday account for 18 of the 25 short hours. The worst gap is Saturday 9–11pm, when the store is short by 4 people.

   The main cause is shift end times: several evening shifts finish at 9pm while it is still busy, and the night shift only starts at 9pm. Moving two Friday and Saturday 17:00–21:00 shifts to 18:00–22:00 would close most of the gap without adding hours.
   
## How it works
make_staff.py -- staff.csv (whole staff data)
make_shifts.py -- shift_patterns.csv (instore shift patterns) 
make_driver.py -- drivers_need.csv (required driver numbers per hour)
instore_coverage.py -- instore_coverage.csv (instore staff on shift per hour)

## Next steps
1. planning rosters as per hourly pizzas and deliveries target.
2. adjusting shifts according to demand 
3. watching labour cost per day and ajusting according to demand 