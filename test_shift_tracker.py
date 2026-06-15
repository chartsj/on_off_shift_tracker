from shift_tracker import get_cycle_position, get_shift_status
from datetime import date

def test_get_cycle_position_same_date():
    
    ref_date= date(2026,6,13)
    
    ref_cycle_pos = 7
    schedule_length=17
        
    target_date = date(2026,6,13)
    target_pos=get_cycle_position(ref_date, ref_cycle_pos, target_date, schedule_length)

    assert target_pos==7


def test_get_cycle_position_one_day_after():
    
    ref_date= date(2026,6,13)
    
    ref_cycle_pos = 7
    schedule_length=17
        
    target_date = date(2026,6,14)
    target_pos=get_cycle_position(ref_date, ref_cycle_pos, target_date, schedule_length)

    assert target_pos==8

def test_get_cycle_position_one_day_before():
    
    ref_date= date(2026,6,13)
    
    ref_cycle_pos = 7
    schedule_length=17
        
    target_date = date(2026,6,12)
    target_pos=get_cycle_position(ref_date, ref_cycle_pos, target_date, schedule_length)

    assert target_pos==6

def test_get_cycle_position_wrap_forward():
    
    ref_date= date(2026,6,13)
    
    ref_cycle_pos = 7
    schedule_length=17
        
    target_date = date(2026,6,30)
    target_pos=get_cycle_position(ref_date, ref_cycle_pos, target_date, schedule_length)

    assert target_pos==7


def test_get_cycle_position_wrap_backward():
    
    ref_date= date(2026,6,13)
    
    ref_cycle_pos = 7
    schedule_length=17
        
    target_date = date(2026,5,27)
    target_pos=get_cycle_position(ref_date, ref_cycle_pos, target_date, schedule_length)

    assert target_pos==7