from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView

from blog.models import Blog


class BlogListView(ListView):
    model = Blog
    template_name = "blog_list.html"
    context_object_name = 'blogs'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(publication_add = True)


class BlogDetailView(DetailView):
    model = Blog
    template_name = "blog_detail.html"
    context_object_name = 'blog'
    def get_object(self, queryset = None):
        self.object = super().get_object(queryset)
        self.object.quantity_views += 1
        self.object.save()
        return self.object

class BlogUpdateView(UpdateView):
    model = Blog
    template_name = "blog_form.html"
    context_object_name = 'blog'
    fields = ('name', 'overview', 'img', 'publication_add')

    def get_success_url(self):
        return reverse("blog:blog_detail", args=[self.object.pk])

class BlogCreateView(CreateView):
    model = Blog
    template_name = "blog_form.html"
    fields = ('name','overview','img','publication_add')
    success_url = reverse_lazy('blog:blog_list')

class BlogDeleteView(DeleteView):
    model = Blog
    template_name = "blog_confirm_delete.html"
    context_object_name = 'blog'
    success_url = reverse_lazy('blog:blog_list')