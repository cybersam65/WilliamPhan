from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Task(models.Model):
    Name = models.CharField(max_length=120)
    Description = models.TextField()
    Due = models.DateTimeField(default=timezone.now)
    TimeAllocated = models.FloatField()
    Importance = models.IntegerField()
    AssessmentTask = models.BooleanField()
    DateCreated = models.DateTimeField(default=timezone.now)
    Creator = models.ForeignKey(User, on_delete=models.CASCADE, null = True, blank = True)
    Completed = models.BooleanField(default=False)

    def __str__(self):
        return self.Name
    
    class Meta:
        ordering = ['-DateCreated']