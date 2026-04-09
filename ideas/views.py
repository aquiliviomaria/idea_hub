from django.shortcuts import render
from .models import Idea

def idea_list(request):
    ideas = Idea.objects.all().order_by('-created_at')
    return render(request, 'ideas/idea_list.html', {'ideas': ideas})