from datetime import date
from decimal import Decimal
from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Expense


class ExpenseModelTests(TestCase):
    def test_expense_can_be_created(self):
        expense = Expense.objects.create(
            title="Notebook",
            amount=Decimal("120.00"),
            category=Expense.Category.EDUCATION,
            expense_date=date(2026, 12, 1),
            payment_method=Expense.PaymentMethod.UPI,
        )
        self.assertEqual(str(expense), "Notebook - ₹120.00")

    def test_total_spending(self):
        Expense.objects.create(
            title="Lunch",
            amount=Decimal("100.00"),
            category=Expense.Category.FOOD,
        )
        Expense.objects.create(
            title="Bus",
            amount=Decimal("40.00"),
            category=Expense.Category.TRAVEL,
        )
        self.assertEqual(Expense.total_spending(), Decimal("140.00"))


class ExpenseAdminWorkflowTests(TestCase):
    def setUp(self):
        self.admin = get_user_model().objects.create_superuser(
            username="admin-test", email="admin@example.com", password="test-pass-123"
        )
        self.client.force_login(self.admin)
        self.list_url = "/admin/expenses/expense/"

    def test_add_edit_delete_expense(self):
        response = self.client.post(
            f"{self.list_url}add/",
            {
                "title": "Test groceries",
                "amount": "45.50",
                "category": "Food",
                "expense_date": "2026-12-10",
                "payment_method": "UPI",
                "notes": "Workflow check",
                "_save": "Save",
            },
        )
        expense = Expense.objects.get(title="Test groceries")
        self.assertEqual(response.status_code, 302)

        response = self.client.post(
            f"{self.list_url}{expense.pk}/change/",
            {
                "title": "Edited groceries",
                "amount": "55.00",
                "category": "Food",
                "expense_date": "2026-12-10",
                "payment_method": "UPI",
                "notes": "Edited",
                "_save": "Save",
            },
        )
        expense.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(expense.title, "Edited groceries")
        self.assertEqual(expense.amount, Decimal("55.00"))

        response = self.client.post(
            f"{self.list_url}{expense.pk}/delete/", {"post": "yes"}
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Expense.objects.filter(pk=expense.pk).exists())

    def test_expense_search_and_category_filter(self):
        Expense.objects.create(
            title="Searchable lunch", amount="25.00", category="Food"
        )
        Expense.objects.create(
            title="Train ticket", amount="80.00", category="Travel",
            payment_method="Cash", expense_date=date(2026, 11, 9),
        )

        response = self.client.get(self.list_url, {"q": "Searchable"})
        self.assertContains(response, "Searchable lunch")
        self.assertNotContains(response, "Train ticket")

        response = self.client.get(self.list_url, {"category__exact": "Food"})
        self.assertContains(response, "Searchable lunch")
        self.assertNotContains(response, "Train ticket")

        response = self.client.get(self.list_url, {"payment_method__exact": "Cash"})
        self.assertContains(response, "Train ticket")
        self.assertNotContains(response, "Searchable lunch")

        response = self.client.get(self.list_url, {"expense_date__year": "2026"})
        self.assertContains(response, "Train ticket")

    def test_invalid_expense_amount_shows_validation_error(self):
        response = self.client.post(
            f"{self.list_url}add/",
            {
                "title": "Invalid expense",
                "amount": "0",
                "category": "Food",
                "expense_date": "2026-12-10",
                "payment_method": "UPI",
                "notes": "",
                "_save": "Save",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ensure this value is greater than or equal to 0.01")
        self.assertFalse(Expense.objects.filter(title="Invalid expense").exists())

    def test_login_logout_and_login_again(self):
        self.client.logout()
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response.url)

        self.assertTrue(self.client.login(username="admin-test", password="test-pass-123"))
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Personal Expense Tracker")

    def test_expense_change_page_is_accessible(self):
        expense = Expense.objects.create(
            title="Viewable record", amount="10.00", category="Food"
        )
        response = self.client.get(f"{self.list_url}{expense.pk}/change/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Viewable record")

    def test_admin_footer_hides_jazzmin_version(self):
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Jazzmin version")
        self.assertContains(response, "All rights reserved.")
