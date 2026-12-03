from django.test import TestCase
from django.urls import reverse
from datetime import date
from decimal import Decimal
from .models import Expense


class ExpenseModelTests(TestCase):

    def setUp(self):
        self.expense = Expense.objects.create(
            title='Lunch',
            amount=Decimal('150.00'),
            category='Food',
            date=date(2026, 12, 2),
            description='Lunch expense'
        )

    def test_expense_creation(self):
        self.assertEqual(self.expense.title, 'Lunch')
        self.assertEqual(self.expense.amount, Decimal('150.00'))

    def test_expense_string_representation(self):
        self.assertEqual(str(self.expense), 'Lunch')


class DashboardTests(TestCase):

    def test_dashboard_loads_successfully(self):
        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Expense Tracker')
class EditExpenseTests(TestCase):

    def setUp(self):
        self.expense = Expense.objects.create(
            title='Lunch',
            amount=Decimal('150.00'),
            category='Food',
            date=date(2026, 12, 2),
            description='Lunch expense'
        )

    def test_edit_expense_successfully(self):
        response = self.client.post(
            reverse('edit_expense', args=[self.expense.id]),
            {
                'title': 'Dinner',
                'amount': '250.00',
                'category': 'Food',
                'date': '2026-12-02',
                'description': 'Updated expense'
            }
        )

        self.assertEqual(response.status_code, 302)

        self.expense.refresh_from_db()

        self.assertEqual(self.expense.title, 'Dinner')
        self.assertEqual(self.expense.amount, Decimal('250.00'))