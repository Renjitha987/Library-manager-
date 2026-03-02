from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Member
from .forms import MemberForm
from django import forms

# CRUD

def member_list(request):
    query = request.GET.get('q', '')
    members = Member.objects.all()
    if query:
        members = members.filter(
            Q(name__icontains=query) |
            Q(membership_id__icontains=query) |
            Q(email__icontains=query)
        )
    return render(request, 'members/member_list.html', {'members': members, 'query': query, 'nav': 'members'})

def member_create(request):
    form = MemberForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('member_list')
    return render(request, 'members/member_form.html', {'form': form, 'nav': 'members'})

def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    form = MemberForm(request.POST or None, instance=member)
    if form.is_valid():
        form.save()
        return redirect('member_list')
    return render(request, 'members/member_form.html', {'form': form, 'nav': 'members'})

def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.delete()
        return redirect('member_list')
    return render(request, 'members/member_confirm_delete.html', {'member': member, 'nav': 'members'})

class FeedbackForm(forms.Form):
    messages = forms.CharField(widget=forms.HiddenInput())


def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            msg_str = form.cleaned_data['messages']
            items = [m.strip() for m in msg_str.split(',') if m.strip()]
            feedback_data = [{'message': m} for m in items]
            return render(request, 'members/feedback_success.html', {'data': feedback_data, 'nav': 'feedback'})
    else:
        form = FeedbackForm()
    return render(request, 'members/feedback_form.html', {'form': form, 'nav': 'feedback'})