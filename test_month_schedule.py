import calendar
from month_schedule import get_month_schedule

def test_get_month_schedule_february_2026_has_28_days():
    result = get_month_schedule(2026,2)
    assert len(result) == 28

def test_get_month_schedule_february_2028_has_29_days():
    result = get_month_schedule(2028, 2)

    assert len(result) == 29


# 13 June 2026 is off
def test_get_month_schedule_reference_date_status():
    result = get_month_schedule(2026, 6)
    assert result[12]=="13 Sat off"


# 27 July 2026 is off
def test_get_month_schedule_27_july_2026_is_off():
    result = get_month_schedule(2026, 7)
    assert result[26]=="27 Mon off"

def test_get_month_schedule_12_Aug_2026_is_off():
    result = get_month_schedule(2026, 8)
    assert result[11]=="12 Wed off"

def test_get_month_schedule_1_April_2026_is_on():
    result = get_month_schedule(2026, 4)
    assert result[0].strip()=="1 Wed on".strip()


def test_get_month_schedule_4_April_2026_is_on():
    result = get_month_schedule(2026, 4)
    assert result[3].strip()=="4 Sat on".strip()

def test_get_month_schedule_5_April_2026_is_off():
    result = get_month_schedule(2026, 4)
    assert result[4].strip()=="5 Sun off".strip()