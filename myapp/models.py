from django.db import models

class JobPost(models.Model):
    company_name = models.CharField(max_length=200)
    province = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    work_time = models.CharField(max_length=200)
    duration = models.CharField(max_length=200, blank=True, null=True)
    salary = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    skills = models.TextField()
    grade = models.CharField(max_length=20)
    method = models.TextField()  # วิธีการสมัคร
    contact = models.CharField(max_length=200)
    type_of_work = models.CharField(max_length=50, choices=[
        ('On-site', 'On-site'),
        ('Hybrid', 'Hybrid'),
        ('Remote', 'Remote'),
    ])
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="uploads/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name


class Fortune(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
