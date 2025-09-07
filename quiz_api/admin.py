from django.contrib import admin
from .models import Option, Question, Quiz
class OptionInline(admin.TabularInline):
  model = Option
  extra = 4
  

class QuestionInline(admin.TabularInline):
  model = Question
  extra = 1
  show_change_link = True
  
@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
  list_display = ('title', 'category', 'created_at')
  list_filter = ('category',)
  inlines = [QuestionInline]
  
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
  list_display = ('text', 'quiz')
  list_filter = ('quiz__category', 'quiz')
  inlines = [OptionInline]
  
admin.site.register(Option)