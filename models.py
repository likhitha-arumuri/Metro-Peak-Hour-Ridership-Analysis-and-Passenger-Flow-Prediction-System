from django.db import models

class PeakAnalysis(models.Model):
    analysis_date = models.DateTimeField(auto_now_add=True)
    peak_start_hour = models.IntegerField()
    peak_end_hour = models.IntegerField()
    avg_trip_density = models.FloatField()

    def __str__(self):
        return f"Analysis {self.analysis_date}"
