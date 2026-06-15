from datetime import date, datetime

schedule=['off', 'on', 'on', 'on', 'on', 'on', 'off', 'off', 'on', 'on', 'on', 'on', 'on', 'on', 'off', 'off', 'off']
schedule_length=len(schedule)
reference_date=date(2026,6,13) 
reference_cycle_pos=7 

def get_valid_date_input()->date:
    while True:
        date_str = input("Enter the date in the format DD/MM/YYYY: ")
        try:
            target_date = datetime.strptime(date_str, "%d/%m/%Y").date()
            break
        except ValueError:
            print("Invalid date format. Please enter the date in the format DD/MM/YYYY.")
    return target_date

def get_cycle_position(reference_date:date, reference_cycle_pos:int, target_date:date, schedule_length:int)->int:
    """
    Returns the cycle position for a given target date.
    """
    time_delta = target_date - reference_date
    days_delta = time_delta.days
    total_days = days_delta + reference_cycle_pos
    target_pos = total_days % schedule_length
    return target_pos

def get_shift_status(schedule:list[str], target_pos:int)->str:
    return schedule[target_pos]


if __name__ == "__main__":
    target_date = get_valid_date_input()
    target_pos = get_cycle_position(reference_date, reference_cycle_pos, target_date, schedule_length)
    shift_status=get_shift_status(schedule, target_pos)
    print(shift_status)