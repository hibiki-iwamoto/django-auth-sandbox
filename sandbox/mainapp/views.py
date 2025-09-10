from django.shortcuts import render
from django.contrib.auth.decorators import login_required

#ログイン必須の指定
@login_required
def index(request):
    return render(request, "mainapp/index.html")