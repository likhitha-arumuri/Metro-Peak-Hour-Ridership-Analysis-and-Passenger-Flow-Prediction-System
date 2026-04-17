from django.shortcuts import render
from .utils import process_gtfs_data, get_station_data, get_next_train

def dashboard_home(request):
    """Main Landing Page"""
    return render(request, 'dashboard/index.html', {
        'next_train': get_next_train(),
        'student_name': 'Ms. Likhitha Arumuri'
    })

def analytics_view(request):
    """Dedicated Peak Analysis Page"""
    wk_df, we_df = process_gtfs_data()
    # Statistical Threshold
    threshold = wk_df['trip_count'].mean() + wk_df['trip_count'].std()
    
    return render(request, 'dashboard/analytics.html', {
        'wk_labels': wk_df['hour'].tolist(),
        'wk_counts': wk_df['trip_count'].tolist(),
        'we_counts': we_df['trip_count'].tolist(),
        'threshold_val': round(threshold, 2),
    })

def map_view(request):
    """Full-Screen Network Map"""
    return render(request, 'dashboard/map.html', {
        'stations': get_station_data()
    })
