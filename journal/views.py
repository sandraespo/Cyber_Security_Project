from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EntryForm
from .models import Entry


@login_required
def entry_list(request):
    entries = Entry.objects.filter(author=request.user)
    return render(request, 'journal/entry_list.html', {'entries': entries})


@login_required
def entry_detail(request, pk):
    # FLAW 1 - Broken Access Control:
    entry = get_object_or_404(Entry, pk=pk)

    # FIX:
    # entry = get_object_or_404(Entry, pk=pk, author=request.user)

    return render(request, 'journal/entry_detail.html', {'entry': entry})


@login_required
def entry_create(request):
    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.author = request.user
            entry.save()
            return redirect('journal:entry_detail', pk=entry.pk)
    else:
        form = EntryForm()
    return render(request, 'journal/entry_form.html', {'form': form})


@login_required
def entry_edit(request, pk):
    entry = get_object_or_404(Entry, pk=pk, author=request.user)
    if request.method == 'POST':
        form = EntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('journal:entry_detail', pk=entry.pk)
    else:
        form = EntryForm(instance=entry)
    return render(request, 'journal/entry_form.html', {'form': form, 'entry': entry})


@login_required
def entry_delete(request, pk):
    entry = get_object_or_404(Entry, pk=pk, author=request.user)
    if request.method == 'POST':
        entry.delete()
        return redirect('journal:entry_list')
    return render(request, 'journal/entry_confirm_delete.html', {'entry': entry})
