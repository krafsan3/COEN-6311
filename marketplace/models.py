from django.conf import settings
from django.db import models

class Textbook(models.Model):
    CONDITION_CHOICES = [
        ('like_new', 'Like New'),
        ('written',  'Written'),
        ('used',     'Used'),
        ('old',      'Old'),
    ]
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='textbooks')
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    edition = models.CharField(max_length=50, blank=True, null=True)
    year = models.PositiveIntegerField()
    course_code = models.CharField(max_length=20)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    availability = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
from django.conf import settings
from django.db import models

# ... keep your existing Textbook model above ...

class Need(models.Model):
    CONDITION_CHOICES = [
        ('like_new', 'Like New'),
        ('written',  'Written'),
        ('used',     'Used'),
        ('old',      'Old'),
    ]

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='needs')
    course_code = models.CharField(max_length=20)  # e.g., COMP346
    preferred_condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('owner', 'course_code')]  # one need per course per user
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.owner.username} NEEDS {self.course_code} ({self.get_preferred_condition_display()})"
