from django.shortcuts import render,redirect
from . import forms
from posts.models import Post


# Create your views here.
def add_post(request):
     if request.method=='POST':
          postForm = forms.PostForm(request.POST)
          if postForm.is_valid():
               postForm.save()
               return redirect('add_post')

     else:
         postForm = forms.PostForm()
     return render(request,'add_post.html',{'form': postForm})



def edit_post(request,id):
     item = Post.objects.get(pk=id)
     # print(Post.title)
     postForm = forms.PostForm(instance=item)
     if request.method=='POST':
          postForm = forms.PostForm(request.POST,instance=item)
          if postForm.is_valid():
               postForm.save()
               return redirect('home')
     return render(request,'add_post.html',{'form': postForm})



def delete_post(request,id):
     item = Post.objects.get(pk=id)
     item.delete()
 
     return redirect('home')
    

