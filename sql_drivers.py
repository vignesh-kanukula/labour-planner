import csv, sqlite3

conn = sqlite3.connect('data/planner.db')
conn.execute('DROP TABLE IF EXISTS drivers_need')
conn.execute('CREATE TABLE drivers_need (day TEXT, hour INTEGER, count INTEGER)')

with open('data/drivers_need.csv') as f:          # use your real file name
    rows = list(csv.DictReader(f))
conn.executemany('INSERT INTO drivers_need VALUES (?, ?, ?)',
                 [(r['day'], int(r['hour']), int(r['count'])) for r in rows])
conn.commit()

def run(q):
    for r in conn.execute(q):
        print(r)

run("SELECT COUNT(*) FROM drivers_need")           # check: should be 118
#Q1. Total driver-hours for each day.
# RESTATE : sum of total driver count per day, group by day
# saturday : 133 for closing we need more drivers 
run("""
SELECT day, SUM(count)
FROM drivers_need
GROUP BY day
ORDER BY SUM(count) DESC
""")
#Q2. The highest number of drivers needed in any single hour, for each day.
#('Monday', 18, 5)
#('Saturday', 17, 13)
#('Sunday', 17, 9)
#('Thursday', 18, 6)
#('Tuesday', 18, 5)
#('Wednesday', 19, 6)
#('Friday', 17, 15)
#one row per day; column = the biggest count in that day; GROUP BY day; no WHERE, no HAVING.run("""
run("""
SELECT day , hour , MAX(count) AS need
FROM drivers_need
GROUP BY day
""")

# Q3: which days have at least one hour needing 10+ drivers?
# friday 17-15
# friday 18-15
# friday 19-15
# saturday 17-13
# saturday 18-13
# saturday 19-13
# friday 20-11
# saturday 20-10
# RESTATE: days with 10 + drivers in each hour, select day hour count where count >= 10
run("""
SELECT  DISTINCT day
FROM drivers_need
WHERE count >= 10
""")

run("""
SELECT day
FROM drivers_need
WHERE count >= 10
GROUP BY day
""")

run("""
SELECT  day
FROM drivers_need
GROUP BY day
HAVING MAX(count) >= 10
""")