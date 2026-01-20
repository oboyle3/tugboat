from django.db import models
class Team(models.Model):
    name = models.CharField(max_length=24)
    rating = models.IntegerField(default=0)
    def __str__(self):
        return f"{self.name} ({self.rating})"