from django.urls import path
from .views import ListPageView, ToggleFieldView, DeleteView, NewTodoView


app_name = 'todo'

urlpatterns = [
    path('', ListPageView.as_view(), name='list'),
    path('<int:pk>/toggle/<str:field>', ToggleFieldView.as_view(), name='toggle'),
    path('<int:pk>', DeleteView.as_view(), name='delete'),
    path('create/', NewTodoView.as_view(), name='create'),
    # path('file/', views.file, name='file'),
    # path('export/', views.export, name='export'),
    # path('edit/<int:pk>', views.edit, name='edit'),
    # path('delete/<int:pk>', views.delete, name='delete'),
]