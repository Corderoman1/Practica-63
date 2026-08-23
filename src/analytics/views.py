from django.utils import json, timezone
from datetime import timedelta
from django.http import JsonResponse

from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.views.generic import TemplateView, View
from django.shortcuts import render

from order.models import Order

class SalesView(LoginRequiredMixin, TemplateView):
    template_name = 'analytics/sales.html'

    def dispatch(self, *args, **kwargs):
        user = self.request.user
        if not user.is_staff:
            return HttpResponse('No tienes permiso para acceder a esta página.', status=401)
        return super(SalesView, self).dispatch(*args, **kwargs)

    def get_context_data(self, *args, **kwargs):
        context = super(SalesView, self).get_context_data(*args, **kwargs)
        qs = Order.objects.all()
        context['orders'] = qs
        context['recent_orders'] = qs.recent().not_refunded()[:5]
        context['shipped_orders'] = qs.recent().by_status('shipped').not_refunded()[:5]
        context['paid_orders'] = qs.recent().by_status('paid').not_refunded()[:5]
        return context


class SalesAjaxView(View):
    def get(self, request, *args, **kwargs):
        data = {}
        if request.user.is_staff:
            qs = Order.objects.all().by_week_range(weeks_ago=5, number_of_weeks=5)
            if request.GET.get('type') == 'week':
                days = 7
                start_date = timezone.now().today() - timedelta(days=days - 1)
                datetime_list = []
                labels = []
                sales_items = []
                bgColor = []
                for i in range(0, days):
                    new_date = start_date + timedelta(days=i)
                    datetime_list.append(new_date)
                    labels.append(new_date.strftime("%a %d"))
                    new_qs = qs.filter(updated__day=new_date.day, updated__month=new_date.month, updated__year=new_date.year)
                    day_total = new_qs.totals_data()['total__sum'] or 0
                    sales_items.append(day_total)
                    if day_total < 50:
                        bgColor.append('rgba(255, 99, 132, 0.2)')
                    else:
                        bgColor.append('rgba(54, 162, 235, 0.2)')
                data['bgColor'] = bgColor
                data['labels'] = labels
                data['data'] = sales_items
        return JsonResponse(data)
    
    
                



    