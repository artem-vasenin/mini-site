from django.views.generic import ListView

from .models import TodoModel


class ListPageView(ListView):
    model = TodoModel
    template_name = 'todo/list.html'
    context_object_name = 'todos'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset()
        ordering = self.request.GET.get('order_by')
        if ordering in ['title', 'is_done', 'important']:
            queryset = queryset.order_by(ordering)
        return queryset
