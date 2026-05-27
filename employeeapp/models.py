from django.db import models

class Employee(models.Model):

    name = models.CharField(max_length=100)

    image = models.ImageField(upload_to='images/')

    pdf_file = models.FileField(upload_to='pdfs/')

    def __str__(self):

        return self.name