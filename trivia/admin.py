from django.contrib import admin
from .models import TriviaQuestion, Property

class TriviaQuestionAdmin(admin.ModelAdmin):
    list_display = ('question_id', 'question_text', 'answer', 'category', 'difficulty', 'property', 'submitter', 'approved')

class PropertyAdmin(admin.ModelAdmin):
    list_display = ('property_id', 'name')


admin.site.register(TriviaQuestion, TriviaQuestionAdmin)
admin.site.register(Property, PropertyAdmin)
# Register your models here.
