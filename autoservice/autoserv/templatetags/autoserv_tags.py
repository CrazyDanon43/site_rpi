from django import template
from ..models import Service, Category, Tag

register = template.Library()

@register.simple_tag(name='get_services')
def get_services():
    return Service.published.all()

@register.inclusion_tag('autoserv/list_services.html')
def show_services(selected_id=0):
    services = Service.published.all()
    return {'services': services, 'selected_id': selected_id}

register = template.Library()

@register.inclusion_tag('autoserv/list_categories.html')
def show_categories(cat_selected=0):
    cats = Category.objects.all()
    return {'cats': cats, 'cat_selected': cat_selected}

@register.inclusion_tag('autoserv/list_tags.html')
def show_all_tags():
    return {'tags': Tag.objects.all()}