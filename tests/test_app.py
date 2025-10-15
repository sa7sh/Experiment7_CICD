import pandas as pd
from app import average_lead_time, city_hotel_percentage

def test_average_lead_time():
    df = pd.DataFrame({'lead_time': [10, 20, 30]})
    assert average_lead_time(df) == 20

def test_city_hotel_percentage():
    df = pd.DataFrame({'hotel': ['City Hotel', 'Resort Hotel', 'City Hotel']})
    result = city_hotel_percentage(df)
    assert round(result, 2) == 66.67
