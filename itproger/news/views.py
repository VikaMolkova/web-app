from django.shortcuts import render, redirect
from .models import Ariles
from .forms import ArilesForm
from django.views.generic import DetailView, UpdateView, DeleteView




# Create your views here.
def news_home(request):
    news = Ariles.objects.order_by('-date')
    return render(request, 'news/news_home.html', {'news': news})

class NewsDetailView(DetailView):
    model = Ariles
    template_name = 'news/details_view.html'
    context_object_name = 'article'

class NewsUpdateView(UpdateView):
    model = Ariles
    template_name = 'news/create.html'

    form_class = ArilesForm

class NewsDeleteView(DeleteView):
    model = Ariles
    success_url = '/news/'
    template_name = 'news/news-delete.html'



def create(request):
    error = ''
    if request.method == 'POST':
        form = ArilesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            error = 'Форма была неверной'

    form = ArilesForm()

    data = {
        "form": form,
        "error": error
    }

    return render(request, 'news/create.html', data)

