from django.urls import path
from .views import ListPageView


app_name = 'todo'

urlpatterns = [
    path('', ListPageView.as_view(), name='list'),
    # path('create/', views.create, name='create'),
    # path('file/', views.file, name='file'),
    # path('export/', views.export, name='export'),
    # path('edit/<int:pk>', views.edit, name='edit'),
    # path('delete/<int:pk>', views.delete, name='delete'),
]