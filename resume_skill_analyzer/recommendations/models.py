from django.db import models

class LearningResource(models.Model):
    skill = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    link = models.URLField()
    difficulty = models.CharField(max_length=20, choices=[
        ("Beginner", "Beginner"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ], default="Beginner")

    def __str__(self):
        return f"{self.skill} - {self.title}"
