from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def form_view(request):
    return render(request, 'form.html')

def result_view(request):
    username = request.GET.get('username', 'Guest')
    full_data = dict(request.GET)
    context = {
        'username': username,
        'full_data': full_data,
    }
    return render(request, 'result.html', context)