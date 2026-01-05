from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    address = models.TextField(blank=True, verbose_name='آدرس')
    phone = models.CharField(max_length=15, blank=True, verbose_name='شماره تلفن')

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'

    def __str__(self):
        return self.username
