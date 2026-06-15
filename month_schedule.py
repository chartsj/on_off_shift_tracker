"""
Displays a monthly work schedule based on a repeating shift cycle

Example output:

June 2026
13 Sat OFF
14 Sun OFF
"""
import calendar
from datetime import date

def get_cycle_position(reference_date:date, reference_cycle_pos:int, target_date:date, schedule_length:int)->int:
    """
    Returns the cycle position for a given target date.
    """
    time_delta = target_date - reference_date
    days_delta = time_delta.days
    total_days = days_delta + reference_cycle_pos
    target_pos = total_days % schedule_length
    return target_pos

def get_month_schedule(year:int, month:int):
    """
    Return the shift schedule for the specified month and year.
    """
    schedule=['off', 'on', 'on', 'on', 'on', 'on', 'off', 'off', 'on', 'on', 'on', 'on', 'on', 'on', 'off', 'off', 'off']
    schedule_length=len(schedule)
    reference_date=date(2026,6,13) 
    reference_cycle_pos=7
    
    first_date_of_month = date(year,month,1)

    target_pos = get_cycle_position(reference_date, reference_cycle_pos, first_date_of_month, schedule_length)

    


    days_in_month=calendar.monthrange(year, month)[1]

    changing_pos=target_pos
    lines=[]
    for i in range(1,days_in_month+1):
        date_num = i
        d = date(year,month, date_num)
        day = d.strftime("%a")
        status = schedule[changing_pos]
        a_record=(date(year,month,date_num), day,status)
        lines.append(a_record)
        changing_pos = (changing_pos+1)%schedule_length
    return lines


def print_month_schedule(year,month):
    print(calendar.month_name[month], year)
    lines=get_month_schedule(year,month)
    for line in lines:
        print(line)

if __name__=="__main__":
    year=2026
    month=7
    print_month_schedule(year,month)

    