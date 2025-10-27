from django.urls import path
from main import views

urlpatterns = [
	path('', views.index, name='index'),
	path('about/', views.about, name='about'),
	path('greeting/<str:name>/', views.greeting, name='greeting'),
	path('time/', views.time_view, name='time'),
	path('user/<int:user_id>/', views.user_profile, name='user'),
	path('contact/', views.contact, name='contact'),
	path('blog/', views.blog, name='blog'),
	path('blog/post/<int:post_id>/', views.blog_post, name='blog_post'),
]
