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
('Saturday', 17, 13)
('Saturday', 18, 13)
('Saturday', 19, 13)
('Friday', 17, 15)
('Friday', 18, 15)
('Friday', 19, 15)
run("""
SELECT day, hour , count
FROM drivers_need
ORDER BY  day DESC
""")