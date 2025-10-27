from django.urls import path, include
from . import views
from .views_react import react_index

urlpatterns = [
    path('react/', react_index, name='react_index'),
    path('', views.home, name='home'),
    path('suppliers/', views.suppliers_list, name='suppliers_list'),
    path('materials/', views.materials_list, name='materials_list'),
    path('po/create/', views.create_po, name='create_po'),
    path('inventory/logs/', views.inventory_logs, name='inventory_logs'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('api/summary/', views.api_summary, name='api_summary'),
    path('export/materials/csv/', views.export_materials_csv, name='export_materials_csv'),
]

# Conditionally include auth URLs
if False:
    urlpatterns.append(path('accounts/', include('django.contrib.auth.urls')))