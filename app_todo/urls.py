from django.urls import path
from .views import ListPageView, ToggleFieldView, DeleteView, NewTodoView, UpdateTodoView, ExportTodoView


app_name = 'todo'

urlpatterns = [
    path('', ListPageView.as_view(), name='list'),
    path('<int:pk>/toggle/<str:field>', ToggleFieldView.as_view(), name='toggle'),
    path('<int:pk>', DeleteView.as_view(), name='delete'),
    path('create/', NewTodoView.as_view(), name='create'),
    path('export/', ExportTodoView.as_view(), name='export'),
    path('edit/<int:pk>', UpdateTodoView.as_view(), name='edit'),
]