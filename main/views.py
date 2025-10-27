from django.shortcuts import render
from django.http import JsonResponse
from datetime import datetime


def index(request):
	return render(request, 'main/index.html')


def about(request):
	context = {
		'title': 'О нас',
		'description': 'Мы занимаемся разработкой веб-приложений на Django.'
	}
	return render(request, 'main/about.html', context)


def contact(request):
	if request.method == 'POST':
		name = request.POST.get('name', 'Неизвестно')
		email = request.POST.get('email', 'Не указан')
		message = request.POST.get('message', 'Пустое сообщение')
		context = {
			'success_message': f'Спасибо, {name}! Ваше сообщение отправлено.'
		}
		return render(request, 'main/contact.html', context)
	return render(request, 'main/contact.html')


def time_view(request):
	now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
	return render(request, 'main/time.html', {"time": now})


def user_profile(request, user_id):
	return JsonResponse({"id": user_id, "name": f"User {user_id}"})
