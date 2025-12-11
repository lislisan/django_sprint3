from django.shortcuts import render
from blog.models import Post


def about(request):
    return render(request, 'pages/about.html')


def rules(request):
    return render(request, 'pages/rules.html')


def homepage(request):

    latest_posts = Post.objects.filter(
        is_published=True
    ).select_related(
        'category', 'author', 'location'
    ).order_by('-pub_date')[:5]

    return render(request, 'pages/homepage.html', {
        'latest_posts': latest_posts
    })
