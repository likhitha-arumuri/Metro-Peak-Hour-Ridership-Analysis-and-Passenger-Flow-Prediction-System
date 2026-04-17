import pandas as pd
import os
from datetime import datetime
from django.conf import settings

def process_gtfs_data():
    """Processes GTFS data for Weekday and Weekend trip counts."""
    data_path = os.path.join(settings.BASE_DIR, 'data', 'kochi_metro_gtfs')
    try:
        stop_times = pd.read_csv(os.path.join(data_path, 'stop_times.txt'))
        
        # Extract hour and handle 24h+ format
        stop_times['hour'] = stop_times['arrival_time'].str.split(':').str[0].astype(int) % 24
        
        # Split based on KMRL service prefixes (WK = Weekday, WE = Weekend)
        wk_trips = stop_times[stop_times['trip_id'].str.startswith('WK')]
        we_trips = stop_times[stop_times['trip_id'].str.startswith('WE')]
        
        all_hours = pd.DataFrame({'hour': range(24)})
        
        wk_data = wk_trips.groupby('hour').size().reset_index(name='trip_count')
        we_data = we_trips.groupby('hour').size().reset_index(name='trip_count')
        
        wk_final = all_hours.merge(wk_data, on='hour', how='left').fillna(0)
        we_final = all_hours.merge(we_data, on='hour', how='left').fillna(0)
        
        return wk_final, we_final
    except Exception as e:
        print(f"Error in processing: {e}")
        dummy = pd.DataFrame({'hour': range(24), 'trip_count': [0]*24})
        return dummy, dummy

def get_station_data():
    """Loads coordinates for the Kochi Metro station heatmap."""
    data_path = os.path.join(settings.BASE_DIR, 'data', 'kochi_metro_gtfs')
    try:
        stops = pd.read_csv(os.path.join(data_path, 'stops.txt'))
        return stops[['stop_name', 'stop_lat', 'stop_lon']].to_dict('records')
    except:
        return []

def get_next_train():
    """Finds the next scheduled arrival based on current system time."""
    data_path = os.path.join(settings.BASE_DIR, 'data', 'kochi_metro_gtfs')
    now = datetime.now().strftime("%H:%M:%S")
    try:
        stop_times = pd.read_csv(os.path.join(data_path, 'stop_times.txt'))
        future_trains = stop_times[stop_times['arrival_time'] > now].sort_values(by='arrival_time')
        if not future_trains.empty:
            return future_trains.iloc[0]['arrival_time']
    except:
        pass
    return "End of Service"
