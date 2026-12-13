from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import BoardModel
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.db import IntegrityError
# Create your views here.

def signupfunc(request):
    alluser = User.objects.all()
    print(alluser)
    user = User.objects.get(username='yasushi')
    print(user.email)
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        # try:
        #     User.objects.get(username=username2)
        #     return render(request, 'signup.html', {'error':'このユーザは登録されています。'})
        # except:
        #     user = User.objects.create_user(username2, '', password2)
        #     return render(request, 'signup.html', {'some':100})
        try:
            user = User.objects.create_user(username, '', password)
            return render(request, 'signup.html', {'some':100})
        except IntegrityError:
            return render(request, 'signup.html', {'error':'このユーザは登録されているよ。'})
    else:
        print(request.GET)
        print('this is not post method')
    return render(request, 'signup.html', {'some':100})

def loginfunc(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('list')
        else:
            return redirect('login')
    return render(request, 'login.html')

@login_required
def listfunc(request):
    object_list = BoardModel.objects.all()
    return render(request, 'list.html', {'object_list' : object_list})

def logoutfunc(request):
    logout(request)
    return redirect('login')

def detailfunc(request, pk):
    # object = BoardModel.objects.get(pk=pk)
    object = get_object_or_404(BoardModel, pk=pk)
    return render(request, 'detail.html', {'object' : object})

def goodfunc(request, pk):
    post = BoardModel.objects.get(pk=pk)
    post.good = post.good + 1
    post.save()
    return redirect('list')

def readfunc(request, pk):
    post = BoardModel.objects.get(pk=pk)
    post2 = request.user.get_username()
    if post2 in post.readtext:
        return redirect('list')
    post.read += 1
    post.readtext = post.readtext + ' ' + post2
    post.save()
    return redirect('list')

class BoardCreate(CreateView):
    template_name = 'create.html'
    model = BoardModel
    fields = ('title', 'content', 'author', 'snsimage')
    success_url = reverse_lazy('list')
    
