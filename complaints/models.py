from django.db import models

STATUS_CHOICES = [
    ('In Progress', 'In Progress'),
    ('Done', 'Done'),
]

DEPARTMENT_CHOICES = [
    ('Water & Sanitation', 'Water & Sanitation'),
    ('Electricity', 'Electricity'),
    ('Roads & Transport', 'Roads & Transport'),
]

URGENCY_CHOICES = [
    ('Low', 'Low'),
    ('Medium', 'Medium'),
    ('High', 'High'),
]

class Complaint(models.Model):
    name = models.CharField(max_length=100)  # Creator name
    description = models.TextField()
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    urgency = models.CharField(max_length=10, choices=URGENCY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='In Progress')
    photo = models.ImageField(upload_to='complaints_photos/', blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    contact_number = models.CharField(max_length=20)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
