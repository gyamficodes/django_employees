from django.shortcuts import redirect, render
from django.contrib.auth.forms import UserCreationForm #this form to creat users 

# Create your views here.
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = UserCreationForm()

    print(form)
    context = {
        'form': form
    }
    return render(request, 'accounts/register.html', context)  