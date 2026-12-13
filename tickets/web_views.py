from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Ticket, Comment
from .form import *

def save_form(request, form_class, title, success, instance=None):
    form = form_class(request.POST or None, instance=instance)
    if form.is_valid():
        form.save()
        return redirect(success)
    return render(request, 'tickets/form.html', {'form': form, 'title': title})

def confirm_delete(request, obj, success):
    if request.method == 'POST':
        obj.delete()
        return redirect(success)
    return render(request, 'tickets/confirm_delete.html', {'object': obj})

# Tickets
def ticket_list(request):
    tickets = Ticket.objects.select_related('category').order_by('-created_at')
    status = request.GET.get('status', '')
    if status:
        tickets = tickets.filter(status=status)
    return render(request, 'tickets/ticket_list.html', {
        'tickets': tickets, 'statuses': Ticket.STATUS, 'current': status,
    })

def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    form = CommentForm(request.POST or None)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.ticket = ticket
        comment.save()
        return redirect('web:ticket_detail', pk=pk)
    return render(request, 'tickets/ticket_detail.html', {'ticket': ticket, 'form': form})

def ticket_create(request):
    return save_form(request, TicketForm, 'New ticket', 'web:ticket_list')

def ticket_edit(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return save_form(request, TicketForm, 'Edit ticket', 'web:ticket_list', ticket)

def ticket_delete(request, pk):
    return confirm_delete(request, get_object_or_404(Ticket, pk=pk), 'web:ticket_list')

# Categories
def category_list(request):
    categories = Category.objects.order_by('name')
    return render(request, 'tickets/category_list.html', {'categories': categories})

def category_create(request):
    return save_form(request, CategoryForm, 'New category', 'web:category_list')

def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    return save_form(request, CategoryForm, 'Edit category', 'web:category_list', category)

def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    return confirm_delete(request, category, 'web:category_list')

# Comments
def comment_edit(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    success = f'/manage/{comment.ticket_id}/'
    return save_form(request, CommentForm, 'Edit comment', success, comment)

def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    return confirm_delete(request, comment, f'/manage/{comment.ticket_id}/')

