from django.shortcuts import render,redirect
from home.models import *
from django.http import HttpResponse
# Create your views here.
def home(request):
    u_name =''
    context = {}
    if request.method == 'POST':
        data = request.POST
        # U_image = request.FILES['recipe_image']
        U_name = data.get('name')
        U_email = data.get('email')
        U_password = data.get('password')

        logins.objects.create(
            U_name = U_name,
            U_email = U_email,
            U_password = U_password 
            )
        print(U_name,U_email,U_password)
        return redirect('/login/')
    queryset = logins.objects.all()
    ex = not queryset.exists()
    print(ex)
    context = {'query':queryset,'exists':ex}
    
    return render(request,'index.htm', context)
    

def delete_U(request, id):
    queryset = logins.objects.get(id = id)
    queryset.delete()
    # return HttpResponse("a")
    return redirect('/login/')