from django.contrib import admin
from .models import Release, Project, Condition, Gate, Artifact, Asset, Inspection, ReleaseGate


class SlugModelAdmin(admin.ModelAdmin):
    readonly_fields = ('slug',)

class UUIDModelAdmin(admin.ModelAdmin):
    readonly_fields = ('uuid',)


admin.site.register(Release, SlugModelAdmin)
admin.site.register(Project, SlugModelAdmin)
admin.site.register(Condition, SlugModelAdmin)
admin.site.register(Gate, SlugModelAdmin)
admin.site.register(Artifact, SlugModelAdmin)
admin.site.register(Asset, SlugModelAdmin)
admin.site.register(Inspection, SlugModelAdmin)
admin.site.register(ReleaseGate, UUIDModelAdmin)
# Register your models here.
