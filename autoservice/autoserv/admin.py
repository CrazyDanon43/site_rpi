from django.contrib import admin, messages
from django.utils.safestring import mark_safe
from .models import Service, Category, Tag, ServiceDetail

class HasTagsFilter(admin.SimpleListFilter):
    title = 'Наличие тегов'
    parameter_name = 'has_tags'

    def lookups(self, request, model_admin):
        return [
            ('yes', 'Есть теги'),
            ('no', 'Без тегов'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'yes':
            return queryset.filter(tags__isnull=False).distinct()
        elif self.value() == 'no':
            return queryset.filter(tags__isnull=True)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'post_photo', 'time_create', 'is_published', 'cat', 'brief_info', 'author')
    list_display_links = ('title',)
    ordering = ['-time_create', 'title']
    list_editable = ('is_published',)
    list_per_page = 5
    search_fields = ['title', 'cat__name']
    list_filter = [HasTagsFilter, 'cat', 'is_published']
    fields = ['title', 'slug', 'content', 'photo', 'post_photo', 'is_published', 'cat', 'tags', 'author']
    readonly_fields = ['post_photo']
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ['tags']

    @admin.display(description="Фото")
    def post_photo(self, service):
        if service.photo:
            return mark_safe(f"<img src='{service.photo.url}' width=50>")
        return "Нет фото"

    @admin.action(description="Опубликовать выбранные услуги")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=True)
        self.message_user(request, f"Опубликовано {count} услуг(и).")

    @admin.action(description="Снять с публикации выбранные услуги")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=False)
        self.message_user(request, f"{count} услуг(и) сняты с публикации.", messages.WARNING)

    actions = ['set_published', 'set_draft']

    @admin.display(description="Краткое описание")
    def brief_info(self, service):
        return f"Описание {len(service.content)} символов."


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    list_display_links = ('id', 'name')


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'tag', 'slug')
    list_display_links = ('id', 'tag')

@admin.register(ServiceDetail)
class ServiceDetailAdmin(admin.ModelAdmin):
    list_display = ('service', 'duration', 'special_offer')
    list_display_links = ('service',)