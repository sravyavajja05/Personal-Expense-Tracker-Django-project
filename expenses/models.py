from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Sum
from django.utils import timezone


class Expense(models.Model):
    class Category(models.TextChoices):
        FOOD = "Food", "Food"
        TRAVEL = "Travel", "Travel"
        EDUCATION = "Education", "Education"
        SHOPPING = "Shopping", "Shopping"
        BILLS = "Bills", "Bills"
        HEALTH = "Health", "Health"
        OTHER = "Other", "Other"

    class PaymentMethod(models.TextChoices):
        CASH = "Cash", "Cash"
        UPI = "UPI", "UPI"
        CARD = "Card", "Card"
        BANK = "Bank Transfer", "Bank Transfer"
        OTHER = "Other", "Other"

    title = models.CharField(max_length=120)
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
    )
    category = models.CharField(max_length=20, choices=Category.choices)
    expense_date = models.DateField(default=timezone.localdate)
    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.UPI,
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-expense_date", "-created_at"]
        verbose_name = "Expense"
        verbose_name_plural = "Expenses"

    def __str__(self):
        return f"{self.title} - ₹{self.amount}"

    @classmethod
    def total_spending(cls):
        return cls.objects.aggregate(total=Sum("amount"))["total"] or 0

    @classmethod
    def category_totals(cls):
        return (
            cls.objects.values("category")
            .annotate(total=Sum("amount"))
            .order_by("-total")
        )
