import argparse,math
from datetime import date

def plan(hours,start,end,days_per_week=7):
    if hours<0 or end<start or not 1<=days_per_week<=7:raise ValueError("Invalid plan")
    days=(end-start).days+1; sessions=max(1,math.floor(days*days_per_week/7))
    return {"sessions":sessions,"hours_per_session":round(hours/sessions,2),"hours_per_week":round(hours/sessions*days_per_week,2)}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("hours",type=float);p.add_argument("end",type=date.fromisoformat);p.add_argument("--days-per-week",type=int,default=7);a=p.parse_args();print(plan(a.hours,date.today(),a.end,a.days_per_week))
