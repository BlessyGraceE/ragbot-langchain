from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Clients
    path('clients/', views.client_list, name='client_list'),
    path('clients/create/', views.client_create, name='client_create'),
    path('clients/<int:pk>/', views.client_detail, name='client_detail'),
    path('clients/<int:pk>/update/', views.client_update, name='client_update'),
    path('clients/<int:pk>/delete/', views.client_delete, name='client_delete'),
    path('clients/<int:pk>/generate-recommendations/', views.generate_recommendations, name='generate_recommendations'),
    
    # Recommendations
    path('recommendations/<int:pk>/', views.recommendation_detail, name='recommendation_detail'),
    
    # Guidelines
    path('guidelines/', views.guidelines_list, name='guidelines_list'),
    path('guidelines/add/', views.guideline_create, name='guideline_create'),
    path('guidelines/<int:pk>/', views.guideline_detail, name='guideline_detail'),
    path('guidelines/<int:pk>/delete/', views.guideline_delete, name='guideline_delete'),
    path('guidelines/<int:pk>/reprocess/', views.reprocess_guideline, name='reprocess_guideline'),
]

