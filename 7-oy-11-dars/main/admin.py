from django.contrib import admin
from .models import Course, Student,Comment
from django.db.models import TextField
from django.forms import Textarea
from django.utils.safestring import mark_safe

admin.site.site_header = "fN40"
admin.site.login_template = 'admin/login.html'
admin.site.logout_template = 'admin/logout.html'




class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('user',)

    formfield_overrides = {
        TextField: {
            "widget": Textarea(attrs={
                "rows": 2,
                "cols": 40,
            })
        },
    }

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)

        for instance in instances:

            if not instance.pk and not instance.user:
                instance.user = request.user

            instance.save()

        formset.save_m2m()


class CourseAdmin(admin.ModelAdmin):
    list_display = ('name','get_image','created','description')
    list_filter = ('created',)
    list_editable = ('created',)
    search_fields = ('name','description','created')

    fieldsets = [
        (
            None,
            {
                'fields':['name','description'],
            }
        ),
        (
            "Media",
            {
                'fields':['poster'],
                'classes': ['collapse'],
                'description':'Bu yerda Rasm va video bor'
            }
        ),
        (
            'Yili',
            {
                'fields':['created']
            }
        )
    ]
    inlines = [
        CommentInline
    ]

    def get_image(self,course):
        if course.poster:
            return mark_safe(f'<img src = "{course.poster.url}">')
        else:
            return '-'
    get_image.short_description = 'Rasmi'










admin.site.register(Course,CourseAdmin)
admin.site.register(Student)