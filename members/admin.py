from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
	list_display = ('name', 'membership_id', 'email', 'active')
	search_fields = ('name', 'membership_id', 'email')
	list_filter = ('active',)
