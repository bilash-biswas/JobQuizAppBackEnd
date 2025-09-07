from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
  phone = models.CharField(max_length=15, blank=True, null=True)
  created_at = models.DateTimeField(auto_now_add=True)
  
  def __str__(self):
    return self.username


class Quiz(models.Model):
  BCS = 'BCS'
  BANK = 'BANK'
  APTITUDE = 'APTITUDE'
  CATEGORY_CHOICES = [
    (BCS, 'BCS Preparation'),
    (BANK, 'Bank Job'),
    (APTITUDE, 'General Aptitude')
  ]
  title = models.CharField(max_length=255)
  category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default=BCS)
  description = models.TextField(blank=True)
  time_limit_minutes = models.IntegerField(default=10)
  created_at = models.DateTimeField(auto_now_add=True)
  
  def __str__(self):
    return f'{self.title} ({self.get_category_display()})'
  
class Question(models.Model):
  quiz = models.ForeignKey(Quiz, related_name='questions', on_delete=models.CASCADE)
  text = models.TextField()
  
  def __str__(self):
    return self.text[:50] + '...'
  
class Option(models.Model):
  question = models.ForeignKey(Question, related_name='options', on_delete=models.CASCADE)
  text = models.CharField(max_length=255)
  is_correct = models.BooleanField(default=False)
  
  def __str__(self):
    return f"{self.text} ({'Correct' if self.is_correct else 'Incorrect'})"