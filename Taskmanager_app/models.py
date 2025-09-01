from django.db import models


class Task(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    status_choices = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    created_at=models.DateTimeField()
    status=models.CharField(max_length=100,choices=status_choices)
    datefield=models.DateField()

    def __str__(self):
        return self.title






# Create your models here.
