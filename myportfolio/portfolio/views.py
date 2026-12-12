from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm

def Index(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for reaching out! Your message has been sent.")
            return redirect('/#hero')
        else:
            messages.error(request, "Please check the form fields below and try again.")
    else:
        form = ContactForm()

    return render(request, 'index.html', {'form': form})