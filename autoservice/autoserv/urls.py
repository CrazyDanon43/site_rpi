from . import views
from django.urls import path, register_converter
from . import converters

register_converter(converters.FourDigitYearConverter, "year4")

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('service/<slug:service_slug>/', views.show_service, name='service'),
    path('services/', views.services_list, name='services_list'),
    path('reviews/', views.reviews, name='reviews'),
    path('category/<slug:cat_slug>/', views.show_category, name='category_services'),
    path('tag/<slug:tag_slug>/', views.show_tag_services, name='tag_services'),
    path('archive/<int:year>/', views.archive, name='archive'),
    path('addservice/', views.addservice, name='addservice'),
]