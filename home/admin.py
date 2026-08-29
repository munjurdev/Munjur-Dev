from django.contrib import admin
from .models import Service, Testimonial, Counter, Banner
from .models import Pricing, Feature

class FeatureInline(admin.TabularInline):
    model = Pricing.features.through
    extra = 1

class PricingAdmin(admin.ModelAdmin):
    inlines = [FeatureInline]
    list_display = ('title', 'price', 'note', 'order_link')
    exclude = ('features',)

admin.site.register(Pricing, PricingAdmin)
admin.site.register(Feature)
admin.site.register(Service)
admin.site.register(Testimonial)
admin.site.register(Counter)
admin.site.register(Banner)