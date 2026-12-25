from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from news.models import News

def news_list_view(request):
    news = News.objects.all().order_by('-id')
    return render(request, 'news.html', {'news': news})

def news_detail_view(request, id):
    news_id = get_object_or_404(News, id=id)
    return render(request, 'news_detail.html', {'news_id': news_id})








# Create your views here.

def news_view(request):
    return HttpResponse('Возвращение людей к Луне. Астронавты миссии NASA Artemis II совершили девятидневный облёт обратной стороны Луны, удалившись от Земли дальше, чем любой человек в истории.')


def about_me_view(request):
    return HttpResponse('Привет меня зовут Радомир в IT я больше 5 лет я программирую на PYTHON, PHP, JS')