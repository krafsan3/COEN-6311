from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from itertools import groupby

from .models import Textbook, Need
from .forms import ConcordiaSignupForm, TextbookForm, NeedForm
from .services import get_textbooks_for_course

# -----------------------------
# Helper for condition ranking
# -----------------------------
_COND_RANK = {'like_new': 3, 'written': 2, 'used': 1, 'old': 0}
def is_condition_ok(available_cond: str, preferred_cond: str) -> bool:
    return _COND_RANK.get(available_cond, -1) >= _COND_RANK.get(preferred_cond, 99)

# -----------------------------
# Home / Search
# -----------------------------
def home(request):
    return render(request, 'index.html')

def search_redirect(request):
    code = (request.GET.get('course_code') or '').strip()
    if not code:
        messages.warning(request, "Please enter a course code (e.g., COMP346).")
        return redirect('home')
    return redirect('textbook_list', course_code=code)

# -----------------------------
# Browse All Courses
# -----------------------------
def browse_all(request):
    """Show all available textbooks grouped by course."""
    books = Textbook.objects.filter(availability=True).order_by('course_code', 'title')
    grouped = {}
    for course, group in groupby(books, key=lambda b: b.course_code.upper()):
        grouped[course] = list(group)
    return render(request, 'browse_all.html', {'grouped': grouped, 'total': books.count()})

# -----------------------------
# Course-specific lists
# -----------------------------
def textbook_list(request, course_code):
    qs = Textbook.objects.filter(course_code__iexact=course_code, availability=True)
    if request.user.is_authenticated:
        qs = qs.exclude(owner=request.user)
    qs = qs.order_by('title')

    paginator = Paginator(qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'textbook_list.html', {
        'course_code': course_code.upper(),
        'page_obj': page_obj,
        'total': qs.count(),
    })

def trade_list(request, course_code):
    qs = Textbook.objects.filter(course_code__iexact=course_code, availability=True)
    if request.user.is_authenticated:
        qs = qs.exclude(owner=request.user)
    qs = qs.order_by('title')

    paginator = Paginator(qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'trade_list.html', {
        'course_code': course_code.upper(),
        'page_obj': page_obj,
        'total': qs.count(),
    })

# -----------------------------
# Authentication
# -----------------------------
def signup_view(request):
    if request.method == 'POST':
        form = ConcordiaSignupForm(request.POST)
        if form.is_valid():
            user = form.create_user()
            login(request, user)
            messages.success(request, "Account created and you’re logged in.")
            return redirect('my_textbooks')
    else:
        form = ConcordiaSignupForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        concordia_id = (request.POST.get('concordia_id') or '').strip()
        password = request.POST.get('password') or ''
        user = authenticate(request, username=concordia_id, password=password)
        if user:
            login(request, user)
            return redirect('my_textbooks')
        messages.error(request, "Invalid Concordia ID or password.")
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.info(request, "You’ve been logged out.")
    return redirect('home')

# -----------------------------
# HAVE features
# -----------------------------
@login_required
def add_textbook_view(request):
    if request.method == 'POST':
        form = TextbookForm(request.POST)
        if form.is_valid():
            tb = form.save(commit=False)
            tb.owner = request.user
            tb.course_code = (tb.course_code or '').strip().upper()
            tb.save()
            messages.success(request, "Textbook added to your HAVE list.")
            return redirect('my_textbooks')
    else:
        form = TextbookForm()
    return render(request, 'add_textbook.html', {'form': form})

@login_required
def my_textbooks_view(request):
    mine = Textbook.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'my_textbooks.html', {'textbooks': mine})

@login_required
def delete_textbook_confirm(request, pk):
    tb = get_object_or_404(Textbook, pk=pk, owner=request.user)
    return render(request, 'confirm_delete.html', {'tb': tb})

@login_required
@require_POST
def delete_textbook_view(request, pk):
    tb = get_object_or_404(Textbook, pk=pk, owner=request.user)
    tb.delete()
    messages.success(request, "Your textbook was removed.")
    return redirect('my_textbooks')

# -----------------------------
# NEED features
# -----------------------------
@login_required
def need_add_view(request):
    if request.method == 'POST':
        form = NeedForm(request.POST)
        if form.is_valid():
            need = form.save(commit=False)
            need.owner = request.user
            need.course_code = (need.course_code or '').strip().upper()
            need.save()
            messages.success(request, f"Registered NEED for {need.course_code}.")
            return redirect('my_needs')
    else:
        form = NeedForm()
    return render(request, 'need_add.html', {'form': form})

@login_required
def my_needs_view(request):
    needs = Need.objects.filter(owner=request.user)
    needs_data = []

    for n in needs:
        fowler_books = get_textbooks_for_course(n.course_code)
        candidates = Textbook.objects.filter(
            course_code__iexact=n.course_code,
            availability=True
        ).exclude(owner=request.user)
        matches = [tb for tb in candidates if is_condition_ok(tb.condition, n.preferred_condition)]
        needs_data.append({
            'need': n,
            'fowler_books': fowler_books,
            'matches': matches,
            'match_count': len(matches),
        })

    return render(request, 'my_needs.html', {'needs_data': needs_data})
