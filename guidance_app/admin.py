from django.contrib import admin
from .models import Skill, UserSubmission, UserReport

admin.site.register(Skill)
admin.site.register(UserSubmission)
admin.site.register(UserReport)