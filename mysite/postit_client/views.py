from django.shortcuts import render
import requests

def posts(request):
    posts = requests.get("http://127.0.0.1:8000/posts/").json()
    print(posts)
    return render(request, template_name="posts.html", context={"posts": posts})

def post(request, post_pk):
    post = requests.get(f"http://127.0.0.1:8000/posts/{post_pk}/").json()
    print(post)
    return render(request, template_name="post.html", context={'post': post})