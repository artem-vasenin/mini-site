import csv
from django.views.generic import ListView, View, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy

from .forms import TodoForm
from .models import TodoModel


class ListPageView(LoginRequiredMixin, ListView):
    model = TodoModel
    template_name = 'app_todo/list.html'
    context_object_name = 'todos'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset()
        ordering = self.request.GET.get('order_by')
        if ordering in ['title', 'is_done', 'important']:
            queryset = queryset.order_by(ordering)
        return queryset


class ToggleFieldView(LoginRequiredMixin, View):
    http_method_names = ['post']
    def post(self, request: HttpRequest, pk: int, field: str):
        if not field or field not in ('is_done', 'important'):
            raise Http404('Недопустимое поле')
        todo = get_object_or_404(TodoModel, pk=pk, user=request.user)
        curr_val = getattr(todo, field)
        setattr(todo, field, not curr_val)
        todo.save(update_fields=[field])
        return redirect('todo:list')


class DeleteView(LoginRequiredMixin, View):
    http_method_names = ['post']

    def post(self, request: HttpRequest, pk: int):
        todo = get_object_or_404(TodoModel, pk=pk, user=request.user)
        todo.delete()
        return redirect('todo:list')


class NewTodoView(LoginRequiredMixin, CreateView):
    model = TodoModel
    form_class = TodoForm
    template_name = 'app_todo/form.html'
    success_url = reverse_lazy('todo:list')

    def form_valid(self, form: TodoForm):
        form.instance.user = self.request.user

        return super().form_valid(form)


class UpdateTodoView(LoginRequiredMixin, UpdateView):
    model = TodoModel
    form_class = TodoForm
    template_name = 'app_todo/form.html'
    success_url = reverse_lazy('todo:list')

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)


class ExportTodoView(LoginRequiredMixin, View):
    http_method_names = ['get']

    def get(self, request: HttpRequest) -> HttpResponse:
        lst = TodoModel.objects.filter(user=request.user).order_by('-created_at')
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = ('attachment; filename="todo.csv"')
        response.write("\ufeff")
        writer = csv.writer(response, delimiter=";")
        writer.writerow(["title", "content", "important", "created_at", "updated_at", "is_done"])

        for w in lst:
            writer.writerow([
                w.title,
                w.content,
                w.important,
                w.created_at.isoformat(),
                w.updated_at.isoformat(),
                w.is_done or '',
            ])

        return response
