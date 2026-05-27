from django.db.models import Sum
from django.utils import timezone
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from apps.core.models import Transaction


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/home.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        user = self.request.user

        now = timezone.now()
        month = self.request.GET.get('month', now.strftime('%Y-%m'))

        transactions = Transaction.objects.filter(
            user=user,
            date__startswith=month,
        )

        income_total = transactions.filter(type='income').aggregate(
            total=Sum('amount')
        )['total'] or 0

        expense_total = transactions.filter(type='expense').aggregate(
            total=Sum('amount')
        )['total'] or 0

        balance = income_total - expense_total

        expenses_by_category = (
            transactions.filter(type='expense')
            .values('category__name')
            .annotate(total=Sum('amount'))
            .order_by('-total')
        )

        top_category = expenses_by_category.first()

        recent = Transaction.objects.filter(user=user).order_by('-date', '-created_at')[:10]

        ctx.update({
            'month': month,
            'income_total': income_total,
            'expense_total': expense_total,
            'balance': balance,
            'recent_transactions': recent,
            'expenses_by_category': expenses_by_category,
            'top_category': top_category,
        })
        return ctx
