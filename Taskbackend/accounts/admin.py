from django.contrib import admin

from accounts.models import User
from accounts.models import OTP

admin.site.site_header = "Task Management Admin"
admin.site.site_title = "Task Management Admin Portal" 
admin.site.index_title = "Welcome to Task Management Admin Portal"
admin.site.register(User)
admin.site.register(OTP)