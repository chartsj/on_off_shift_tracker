"""
show  weekend off in a month
"""
# get_month_schedule(year:int, month:int)
import csv
import calendar
from datetime import date
from month_schedule import get_month_schedule

def weekend_off_in_month(year:int,month:int):
    month_schedule=get_month_schedule(year, month) 
    """
    get_month_schedule function return this 
    [
    (datetime.date(2026, 7, 1), 'Wed', 'on'),
    (datetime.date(2026, 7, 2), 'Thu', 'on'),
    ]
    """
    """
    date object:
    
    0 Mon
    1 Tue
    4 Fri
    5 Sat
    6 Sun 
    """
    list_of_wkend=[] # [(datetime.date(2026, 7, 4), 'Sat', 'off'),(datetime.date(2026, 7, 5), 'Sun', 'off'),]
    for record in month_schedule:
        date_obj,day,status = record #can remove day ltr, cause day can be derived from date_obj
        if (date_obj.weekday() == 5 or date_obj.weekday()==6) and status=='off':
            list_of_wkend.append(record)
            

    return list_of_wkend


def export_weekend_off_days_1month_to_csv(month,year,weekend_off_days:list):
    filename=f"weekend_off_{calendar.month_name[month]}_{year}.csv"
    with open(filename, mode="w", newline="") as file:
        writer=csv.writer(file)
        writer.writerow(["Date","Day","Status"])
        for item in weekend_off_days:
            writer.writerow(item)

def export_weekend_off_days_range_to_csv(begin_month,begin_year,end_month, end_year):

    
    if (begin_year,begin_month)>(end_year,end_month):
        raise ValueError("Begin month/year must be before or equal to end month/year")

    
    list_final=[] #[[dateobj1,dateobj2],[],...]
    current_year = begin_year
    current_month = begin_month

    while (current_year,current_month)<=(end_year,end_month):
        list_intermediate=weekend_off_in_month(current_year,current_month)
        list_final.append(list_intermediate)
        current_month+=1

        if current_month==13:
            current_month=1
            current_year+=1
    
    filename=f'{calendar.month_name[begin_month]}{begin_year}_to_{calendar.month_name[end_month]}{end_year}.csv'

    with open(filename, mode="w", newline="") as file:
        writer=csv.writer(file)
        for month_list_of_tuple in list_final: # month_list_of_tuple looks like [(date_obj, day,status)]
            date_obj = month_list_of_tuple[0][0]
            date_obj_month = date_obj.month
            date_obj_year=date_obj.year
            writer.writerow([f"{calendar.month_name[date_obj_month]} {date_obj_year}"])
            for record in month_list_of_tuple:
                record_date = record[0]
                record_day = record_date.strftime("%a") # record_day = 'Sat'
                writer.writerow([record_date,record_day, 'off'])
            writer.writerow([])


    
if __name__=='__main__':
    export_weekend_off_days_range_to_csv(6,2026,12,2027)
    
    
