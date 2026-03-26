from django.db import models

class JobRole(models.Model):
    name = models.CharField(max_length=100, unique=True)
    required_skills = models.TextField(help_text="Comma separated skills")

    def __str__(self):
        return self.name
