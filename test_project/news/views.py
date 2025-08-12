from django.shortcuts import render, redirect
from .models import Articles
from .forms import ArticlesForm
from django.views.generic import DetailView, UpdateView, DeleteView



# вивід усіх статтей на сторінці /news/home
def news_home(request):
    news = Articles.objects.order_by('-date') # Сортування за датою (нові спочатку)
    return render(request, 'news/news_home.html', {'news': news})



class NewsDetailView(DetailView):
    model = Articles
    template_name = 'news/details_view.html'
    context_object_name = 'article'



class NewsUpdateView(UpdateView):
    model = Articles
    template_name = 'news/create.html'
    form_class = ArticlesForm



class NewsDeleteView(DeleteView):
    model = Articles
    success_url = '/news/'
    template_name = 'news/news_delete.html'


# обробка натискання кнопки та додавання полів форми до create.html
def create(request):
    error = ''
    if request.method == 'POST':
        form = ArticlesForm(request.POST)
        if form.is_valid(): # Валідація даних
            form.save() # Збереження в БД
            return redirect('news_home') # Перенаправлення на головну
        else:
            error = 'Невірно введена форма'

    # запис форми для корректного виводу у create.html
    form = ArticlesForm()
    data = {
        'form' : form,
        'error' : error
    }
    return render(request, 'news/create.html', data)