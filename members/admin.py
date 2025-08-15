from django.contrib import admin
from .models import Member, Item, UploadedImage, Horoscope, HoroscopeHist, UserDetails, LegoBrick, Ornament


# Register your models here.
class MemberAdmin(admin.ModelAdmin):
    list_display = ('firstname', 'lastname', 'joined_date')
    prepopulated_fields = {'slug': ('firstname', 'lastname')}

class ItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'desc', 'price')
    prepopulated_fields = {'slug': ('title', 'desc')}

class UploadedImageAdmin(admin.ModelAdmin):
    list_display = ('image', 'user', 'uploadDtTm')

class HoroscopeAdmin(admin.ModelAdmin):
    list_display = ('horoscope_id', 'sign', 'today')

class UserDetailsAdmin(admin.ModelAdmin):
    list_display = ('user', 'date_of_birth')

class LegoBrickAdmin(admin.ModelAdmin):
    list_display = ('brick_id', 'lego_id','rebrick_id', 'piece_id', 'name', 'hex_cd')

class HoroscopeHistAdmin(admin.ModelAdmin):
    list_display = ('horo_hist_id', 'sign', 'date', 'horoscope')

class OrnamentAdmin(admin.ModelAdmin):
    list_display = ('name', 'desc', 'last_used', 'user', 'image', 'tags', 'year')

admin.site.register(Member, MemberAdmin)
admin.site.register(Item, ItemAdmin)
admin.site.register(UploadedImage, UploadedImageAdmin)
admin.site.register(Horoscope, HoroscopeAdmin)
admin.site.register(HoroscopeHist, HoroscopeHistAdmin)
admin.site.register(UserDetails, UserDetailsAdmin)
admin.site.register(LegoBrick, LegoBrickAdmin)
admin.site.register(Ornament, OrnamentAdmin)