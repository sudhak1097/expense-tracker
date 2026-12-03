
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.dateparse import parse_date
from decimal import Decimal, InvalidOperation
from .models import Expense
from django.utils import timezone
from django.db.models import Sum
import csv
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404


def dashboard(request):
    expenses = Expense.objects.all().order_by('-date')

    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    if start_date:
        expenses = expenses.filter(date__gte=start_date)

    if end_date:
        expenses = expenses.filter(date__lte=end_date)

    total_expenses = sum(
        (expense.amount for expense in expenses),
        Decimal('0.00')
    )

    today = timezone.localdate()

    monthly_expenses = sum(
        (
            expense.amount
            for expense in expenses.filter(
                date__year=today.year,
                date__month=today.month
            )
        ),
        Decimal('0.00')
    )

    category_data = (
        expenses
        .values('category')
        .annotate(total=Sum('amount'))
        .order_by('category')
    )

    category_labels = [
        item['category'] for item in category_data
    ]

    category_totals = [
        float(item['total']) for item in category_data
    ]

    context = {
        'expenses': expenses,
        'total_expenses': total_expenses,
        'monthly_expenses': monthly_expenses,
        'category_labels': category_labels,
        'category_totals': category_totals,
    }

    return render(request, 'tracker/dashboard.html', context)

    
def add_expense(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        amount_value = request.POST.get('amount', '').strip()
        category = request.POST.get('category', '').strip()
        date_value = request.POST.get('date', '').strip()
        description = request.POST.get('description', '').strip()

        if not title or not amount_value or not category or not date_value:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'tracker/expense_form.html')
        if category not in ['Food', 'Travel', 'Shopping', 'Bills', 'Healthcare', 'Other']:
            messages.error(request, 'Please select a valid category.')
            return render(request, 'tracker/expense_form.html')

        try:
            amount = Decimal(amount_value)
            expense_date = parse_date(date_value)

            if not amount.is_finite() or amount <= 0:
                raise ValueError

            if not expense_date:
                raise ValueError
            if category not in dict(Expense.CATEGORY_CHOICES):
                raise ValueError

        except (InvalidOperation, ValueError):
            messages.error(request, 'Please enter a valid amount and date.')
            return render(request, 'tracker/expense_form.html')

        Expense.objects.create(
            title=title,
            amount=amount,
            category=category,
            date=expense_date,
            description=description
        )

        messages.success(request, 'Expense added successfully!')
        return redirect('dashboard')

    return render(request, 'tracker/expense_form.html')

def edit_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        amount_value = request.POST.get('amount', '').strip()
        category = request.POST.get('category', '').strip()
        date_value = request.POST.get('date', '').strip()
        description = request.POST.get('description', '').strip()

        if not title or not amount_value or not category or not date_value:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'tracker/expense_form.html', {'expense': expense})

        try:
            amount = Decimal(amount_value)
            expense_date = parse_date(date_value)

            if not amount.is_finite() or amount <= 0:
                raise ValueError

            if not expense_date:
                raise ValueError

            if category not in dict(Expense.CATEGORY_CHOICES):
                raise ValueError

        except (InvalidOperation, ValueError):
            messages.error(request, 'Please enter valid expense details.')
            return render(request, 'tracker/expense_form.html', {'expense': expense})

        expense.title = title
        expense.amount = amount
        expense.category = category
        expense.date = expense_date
        expense.description = description
        expense.save()

        messages.success(request, 'Expense updated successfully!')
        return redirect('dashboard')

    return render(request, 'tracker/expense_form.html', {'expense': expense})

def export_expenses_csv(request):
    expenses = Expense.objects.all().order_by('-date')

    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    if start_date:
        start_date = parse_date(start_date)

        if not start_date:
            messages.error(request, 'Please enter a valid start date.')
            return redirect('dashboard')

        expenses = expenses.filter(date__gte=start_date)

    if end_date:
        end_date = parse_date(end_date)

        if not end_date:
            messages.error(request, 'Please enter a valid end date.')
            return redirect('dashboard')

        expenses = expenses.filter(date__lte=end_date)

    if start_date and end_date and start_date > end_date:
        messages.error(request, 'Start date cannot be after end date.')
        return redirect('dashboard')

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="expenses.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Title',
        'Amount',
        'Category',
        'Date',
        'Description'
    ])

    for expense in expenses:
        writer.writerow([
            expense.title,
            expense.amount,
            expense.category,
            expense.date,
            expense.description
        ])

    return response
