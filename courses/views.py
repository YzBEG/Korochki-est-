from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .forms import LearningRequestForm
from .models import LearningRequest

def index(request):
    return render(request, 'courses/index.html')

@login_required
def my_requests(request):
    user_requests = LearningRequest.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'courses/my_requests.html', {'requests': user_requests})

@login_required
def create_request(request):
    if request.method == 'POST':
        form = LearningRequestForm(request.POST)
        if form.is_valid():
            learning_request = form.save(commit=False)
            learning_request.user = request.user
            learning_request.status = 'new'
            learning_request.save()
            messages.success(request, 'Заявка успешно отправлена на рассмотрение!')
            return redirect('my_requests')
    else:
        form = LearningRequestForm()
    
    return render(request, 'courses/create_request.html', {'form': form})