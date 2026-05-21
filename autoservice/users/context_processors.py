def get_autoserv_context(request):
    mainmenu = [
        {'title': 'Главная', 'url_name': 'home'},
        {'title': 'О сайте', 'url_name': 'about'},
        {'title': 'Контакты', 'url_name': 'contact'},
        {'title': 'Услуги', 'url_name': 'services_list'},
    ]
    return {'mainmenu': mainmenu}