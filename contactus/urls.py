from . import views
from django.urls import path

urlpatterns = [
    path('', views.contactus, name='contact-us'),
    path('form', views.contactusform, name='contact-us-form'),
    path('create/', views.contact_create, name='contact_create'),
    path('list/', views.contact_list, name='contact_list'),
    path('<int:pk>/', views.contact_detail, name='contact_detail'),
    path('<int:pk>/update/', views.contact_update, name='contact_update'),
    path('<int:pk>/delete/', views.contact_delete, name='contact_delete'),
]