from django.shortcuts import render

# Create your views here.
def home_page_view(request):
    return render(request,'index.html')
from testapp.models import HydJobs,PuneJobs,BangloreJobs
def Hyd_jobs_view(request):
    jobs_list = HydJobs.objects.all()
    my_dict = {'jobs_list':jobs_list}
    return render(request,'index1.html',my_dict)
def PuneJobs_view(request):
    jobs_list = PuneJobs.objects.all()
    my_dict = {'jobs_list':jobs_list}
    return render(request,'index2.html',my_dict)
def Banglore_view(request):
    jobs_list = BangloreJobs.objects.all()
    my_dict = {'jobs_list':jobs_list}
    return render(request,'index3.html',my_dict)