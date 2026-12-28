from planner import plan
from datetime import date
assert plan(10,date(2027,1,1),date(2027,1,7),5)["hours_per_session"]==2
