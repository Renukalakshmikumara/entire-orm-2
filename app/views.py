from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from app.models import *
from django.db.models.functions import Length

def insert_topic(request):
    tn = input('enter topic name')
    TTO = Topic.objects.get_or_create(topic_name = tn)
    if TTO[1]:
        QLTO = Topic.objects.all()
        d = {'QLTO' : QLTO}
        return render(request,'display_topic.html',d)
    else:
        return HttpResponse('topic is already Created')

def insert_webpage(request):
    tn = input('enter topic name')
    To = Topic.objects.get(topic_name = tn)
    nam = input('Enter name')
    url = input('Enter url')
    LWO = webpage.objects.get_or_create(topic_name = To,name = nam, url = url)
    if LWO[1]:
        QLWO = WebPage.objects.all()
        d = {'QLWO' : QLWO}
        return render(request,'display_webpage.html',d)
    else:
        return HttpResponse('WebPage is already Created')

def insert_accessrecord(request):
    wid=int(input('enter webpage id'))
    WO = WebPage.objects.get(id = wid)
    auth = input('Enter Author ')
    dte = input('Enter Date ')
    LAO = AccessRecord.objects.get_or_create(name = WO, author = auth, date = dte)
    if LAO[1]:
        return HttpResponse('AccessRecord Created')
    else:
        return HttpResponse('AccessRecord is already Created')

def display_topic(request):
    QLTO = Topic.objects.all()
    d = {'QLTO' : QLTO}
    return render(request,'display_topic.html',d)

def display_webpage(request):
    QLWO = Webpage.objects.all()
    QLWO =Webpage.objects.filter(topic_name="cricket")
    QLWO = Webpage.objects.exclude(topic_name="cricket")
    QLWO = Webpage.objects.all()[2:4:]
    QLWO = Webpage.objects.all()[2:5:2]
    QLWO = Webpage.objects.all()[::-1]
    QLWO = Webpage.objects.all().order_by('name')
    QLWO = Webpage.objects.all().order_by('-name')
    QLWO = Webpage.objects.all().order_by(Length('name'))
    QLWO = Webpage.objects.all().order_by(Length('name').desc())
    QLWO = Webpage.objects.all()
    QLWO = Webpage.objects.filter(id__in=(2,5))
    QLWO = Webpage.objects.filter(id__range=(2,5))
    QLWO = Webpage.objects.filter(id__gte=2)
    QLWO = Webpage.objects.filter(name__startswith='R')
    QLWO = Webpage.objects.filter(name__endswith='T')
    QLWO = Webpage.objects.filter(name__contains='R')
    QLWO = Webpage.objects.filter(name__regex='^r\w*')
    QLWO = Webpage.objects.filter(name__isnull=False)
    QLWO = Webpage.objects.filter()
    QLWO = Webpage.objects.filter(name__isnull=False)
    QLWO = Webpage.objects.select_related('topic_name').filter(topic_name="cricket")
    QLWO = Webpage.objects.all()
 
    d = {'QLWO' : QLWO}
    return render(request,'display_webpage.html',d)



def display_access(request):
    QLAO=AccessRecord.objects.all()
    QLAO=AccessRecord.objects.filter(date='2025-10-11')
    QLAO=AccessRecord.objects.filter(date__month='10')
    QLAO=AccessRecord.objects.filter(date__year=2025)
    QLAO=AccessRecord.objects.filter(date__day='11')
    d={'QLAO':QLAO}
    return render(request,'display_access.html',d)


def update_webpage(request):
    #UPDATING QUERY
    Webpage.objects.filter(name="msd").update(ur1='https://ms dhoni.com')
    Webpage.objects.filter(topic_name='football').update(email='ronaldo@gmail.com')
    Webpage.objects.filter(name="ashwin").update(ur1='https://ashwin.com')
    Webpage.objects.filter(name="rohit").update(topic_name='cricket')
    Webpage.objects.filter(name="virat").update(topic_name='chess')
    Webpage.objects.update_or_create(name='virat',defaults={'url':'https://virat.com'})
    Webpage.objects.update_or_create(topic_name='cricket',defaults={'email':'cricket@gmail.com'})
    Webpage.objects.update_or_create(name='raina',defaults={'url':'https://virat.com'})
    CTO=Topic.objects.get(topic_name='cricket')
    Webpage.objects.update_or_create(name='mahirat',defaults={'topic_name':CTO})
    Webpage.objects.update_or_create(name='raina',defaults={'topic_name':CTO})



#AFTER UPDATION WE ARE FETCHING ALL DATA
    QLWO = Webpage.objects.all()
 
    d = {'QLWO' : QLWO}
    return render(request,'display_webpage.html',d)

def delete_webpage(request): 
    Webpage.objects.filter(name="msd").delete()
    Webpage.objects.all().delete()
    QLWO = Webpage.objects.all()
 
    d = {'QLWO' : QLWO}
    return render(request,'display_webpage.html',d)