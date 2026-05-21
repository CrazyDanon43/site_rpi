from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import redirect, render, get_object_or_404
from .models import Service, Category, Tag
from .forms import AddServiceForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import permission_required

menu = [
    {'title': 'Главная', 'url_name': 'home'},
    {'title': 'О сайте', 'url_name': 'about'},
    {'title': 'Контакты', 'url_name': 'contact'},
    {'title': 'Услуги', 'url_name': 'services_list'},
]

def index(request):
    data = {'title': 'Главная страница', 'menu': menu}
    return render(request, 'autoserv/index.html', data)

def about(request):
    return render(request, 'autoserv/about.html', {'title': 'О сайте', 'menu': menu})

def contact(request):
    return render(request, 'autoserv/contact.html', {'title': 'Контакты', 'menu': menu})

def services_list(request):
    services = Service.published.all()
    data = {
        'title': 'Наши услуги',
        'menu': menu,
        'services': services,
        'cat_selected': 0,
    }
    return render(request, 'autoserv/services.html', data)

def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    services = Service.published.filter(cat=category)
    data = {
        'title': f'Категория: {category.name}',
        'menu': menu,
        'services': services,
        'cat_selected': category.pk,
    }
    return render(request, 'autoserv/services.html', data)


def show_service(request, service_slug):
    post = get_object_or_404(Service, slug=service_slug)
    data = {
        'title': post.title,
        'menu': menu,
        'service': post,
    }
    return render(request, 'autoserv/service.html', data)

def services_list(request):
    services = Service.published.all()
    data = {'title': 'Наши услуги', 'menu': menu, 'services': services}
    return render(request, 'autoserv/services.html', data)

def reviews(request):
    context = {
        'title': 'Отзывы',
        'menu': menu,
        'reviews': [
            {'name': 'Иван Петров', 'rating': 5, 'text': 'Отличный сервис! Починили быстро.', 'date': '15.05.2023'},
            {'name': 'Елена Смирнова', 'rating': 5, 'text': 'Очень довольна, рекомендую!', 'date': '22.04.2023'},
            {'name': 'Алексей Козлов', 'rating': 5, 'text': 'Профессиональный подход.', 'date': '10.03.2023'},
        ],
    }
    return render(request, 'autoserv/reviews.html', context)

def archive(request, year):
    if year > 2026:
        return redirect('home', permanent=True)
    return HttpResponse(f"<h1>Архив</h1><p>{year}</p>")

def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Страница не найдена</h1>")

def show_tag_services(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    services = Service.published.filter(tags=tag)
    data = {
        'title': f'Услуги по тегу: {tag.tag}',
        'menu': menu,
        'services': services,
        'cat_selected': 0,
    }
    return render(request, 'autoserv/services.html', data)

@login_required
@permission_required('autoserv.add_service', raise_exception=True)
def addservice(request):
    if request.method == 'POST':
        form = AddServiceForm(request.POST, request.FILES)
        if form.is_valid():
            service = form.save(commit=False)
            service.author = request.user
            service.save()
            form.save_m2m()
            return redirect('services_list')
    else:
        form = AddServiceForm()
    return render(request, 'autoserv/addservice.html', {
        'title': 'Добавление услуги',
        'menu': menu,
        'form': form,
    })