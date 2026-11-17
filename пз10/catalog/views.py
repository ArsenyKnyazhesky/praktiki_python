from django.shortcuts import render, redirect, get_object_or_404
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import BookInstance, Author


class LoanedBooksByUserListView(LoginRequiredMixin, generic.ListView):
    model = BookInstance
    template_name = 'catalog/bookinstance_list_borrowed_user.html'
    paginate_by = 10

    def get_queryset(self):
        return BookInstance.objects.filter(
            borrower=self.request.user,
            status='2'
        ).order_by('due_back')


def authors_add(request):
    author = Author.objects.all()
    return render(
        request,
        'catalog/authors_add.html',
        {'author': author}
    )


def create(request):
    if request.method == 'POST':
        author = Author.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            date_of_birth=request.POST.get('date_of_birth') or None,
            date_of_death=request.POST.get('date_of_death') or None
        )
        return redirect('/catalog/authors_add/')

    return render(request, 'catalog/authors_add.html')


def delete(request, id):
    author = get_object_or_404(Author, id=id)
    if request.method == 'POST':
        author.delete()
        return redirect('/catalog/authors_add/')

    return render(request, 'catalog/confirm_delete.html', {'author': author})


def edit1(request, id):
    author = get_object_or_404(Author, id=id)

    if request.method == 'POST':
        author.first_name = request.POST.get('first_name')
        author.last_name = request.POST.get('last_name')
        author.date_of_birth = request.POST.get('date_of_birth') or None
        author.date_of_death = request.POST.get('date_of_death') or None
        author.save()

        return redirect('/catalog/authors_add/')

    return render(request, 'catalog/edit1.html', {'author': author})