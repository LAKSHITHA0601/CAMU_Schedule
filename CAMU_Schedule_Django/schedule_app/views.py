from django.shortcuts import render
def home(request):
    return render(request, "schedule_app/index.html")
