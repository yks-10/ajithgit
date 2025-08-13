from django.db import models
from django.utils.translation import gettext_lazy as _


class Student(models.Model):
    GENDER_CHOICES = [
        ('M', _('Male')),
        ('F', _('Female')),
        ('O', _('Other')),
    ]
    
    first_name = models.CharField(_('First Name'), max_length=100)
    last_name = models.CharField(_('Last Name'), max_length=100)
    email = models.EmailField(_('Email'), unique=True)
    phone_number = models.CharField(_('Phone Number'), max_length=15)
    date_of_birth = models.DateField(_('Date of Birth'))
    gender = models.CharField(_('Gender'), max_length=1, choices=GENDER_CHOICES)
    address = models.TextField(_('Address'))
    city = models.CharField(_('City'), max_length=100)
    state = models.CharField(_('State'), max_length=100)
    country = models.CharField(_('Country'), max_length=100)
    enrollment_date = models.DateField(_('Enrollment Date'), auto_now_add=True)
    is_active = models.BooleanField(_('Active'), default=True)
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Student')
        verbose_name_plural = _('Students')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
