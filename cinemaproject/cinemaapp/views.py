from django.shortcuts import render, redirect
from .forms import MovieForm

# Create your views here.
def form(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/cinema/form')  
    else:
        form = MovieForm()
    
    return render(request, 'cinemaapp/movie_form.html', {'form': form})