from django.contrib import admin, messages
from django.db.models import Sum
from .models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "amount",
        "category",
        "expense_date",
        "payment_method",
    )
    list_filter = ("category", "payment_method", "expense_date")
    search_fields = ("title", "notes")
    date_hierarchy = "expense_date"
    ordering = ("-expense_date",)
    list_per_page = 25
    readonly_fields = ("created_at", "updated_at")
    actions = ("show_selected_total",)

    fieldsets = (
        ("Expense details", {
            "fields": (
                "title",
                "amount",
                "category",
                "expense_date",
                "payment_method",
                "notes",
            )
        }),
        ("Record information", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )

    @admin.action(description="Show total of selected expenses")
    def show_selected_total(self, request, queryset):
        total = queryset.aggregate(total=Sum("amount"))["total"] or 0
        self.message_user(
            request,
            f"Total of selected expenses: ₹{total:.2f}",
            level=messages.INFO,
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context["overall_expense_total"] = Expense.total_spending()
        extra_context["category_expense_totals"] = list(Expense.category_totals())
        return super().changelist_view(request, extra_context=extra_context)
