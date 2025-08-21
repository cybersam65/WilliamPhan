from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from datetime import datetime, date
from django.shortcuts import render
from django.http import HttpResponse
from django.views import generic
from django.utils.safestring import mark_safe
from django.utils.decorators import method_decorator
from django.views import View
from django.db.models.functions import TruncMonth #
from django.db.models import DateField #
from .models import *
from .calendarview import Calendar
from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .serializers import TaskSerializer
from .models import Task
from django.utils import timezone

class TaskListView(generics.ListAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    filter_backends = [filters.OrderingFilter, filters.SearchFilter, DjangoFilterBackend]
    ordering_fields = ['Due', 'Importance', 'DateCreated', 'Name', 'TimeAllocated']
    filterset_fields = ['Completed', 'AssessmentTask']
    search_fields = ['Description']

@method_decorator(login_required, name='dispatch')
class CalendarView(generic.ListView):
    model = Task
    template_name = 'Taskly/calendar.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # get's the current date on the calendar the user is at (either today or a different day as he or she scrolls through the different months)
        d = get_date(self.request.GET.get('day', None))

        # Instantiate our calendar class with today's year and date
        cal = Calendar(d.year, d.month)

        # Call the formatmonth method, which returns our calendar as a table
        html_cal = cal.formatmonth(self.request, withyear=True) #collects parameters in the brackets and passes these parameters to the formatmonth method
        context['calendar'] = mark_safe(html_cal)

        #Stars here
        # Get all due months with tasks (only for the logged-in user)
        task_months = Task.objects.filter(Creator=self.request.user).annotate(month=TruncMonth('Due')).values_list('month', flat=True).distinct()

        task_months = sorted(set((dt.year, dt.month) for dt in task_months))

        current = (d.year, d.month)
        next_due = None
        prev_due = None
        next_months = []
        prev_months = []

        if task_months:
            current = (d.year, d.month)

        all_after = [m for m in task_months if m > current]
        all_before = [m for m in task_months if m < current]

        if all_after:
            next_due = all_after[0]
            next_months = get_month_range(current, next_due)

        if all_before:
            prev_due = all_before[-1]
            prev_months = get_month_range(prev_due, current)

        context['year'] = d.year
        context['month'] = d.month
        context['prev_due'] = prev_due
        context['next_due'] = next_due
        context['prev_months'] = prev_months
        context['next_months'] = next_months

        return context
    
def get_month_range(start, end):
    """Return list of (year, month) tuples between start and end inclusive."""
    year, month = start
    end_year, end_month = end

    months = []
    while (year, month) <= (end_year, end_month):
        months.append((year, month))
        if month == 12:
            month = 1
            year += 1
        else:
            month += 1
    return months

def get_date(req_day):
    if req_day:
        year, month = (int(x) for x in req_day.split('-'))
        return date(year, month, day=1)
    return datetime.today()

def time_remaining(task):
    #Calculates time left until a task is due to identify urgency

    if task.Completed:
        task.is_completed = True
        task.over_due = False
        task.very_urgent = False
        task.quite_urgent = False
        task.mid_urgent = False
        task.not_urgent = False
        return task

    now = timezone.now()
    due_datetime = task.Due
    time_left = due_datetime - now

    total_seconds = int(time_left.total_seconds())

    days_until_due = total_seconds // 86400  # seconds per day
    hours_until_due = (total_seconds % 86400) // 3600
    minutes_until_due = (total_seconds % 3600) // 60
    seconds_until_due = total_seconds % 60

    # Attach these as attributes to task for template use
    task.days_until_due = days_until_due
    task.hours_until_due = hours_until_due
    task.minutes_until_due = minutes_until_due
    task.seconds_until_due = seconds_until_due

    task.over_due = days_until_due < 0                  #Overdue warning: Dark red
    task.very_urgent = 0 <= days_until_due <= 1         #Very urgent warning: Bright red
    task.quite_urgent = 1 < days_until_due <= 3         #Quite urgent warning: Orange
    task.mid_urgent = 3 < days_until_due <= 7           #Somewhat urgent warning: Yellow
    task.not_urgent = days_until_due > 7                #Not urgent warning: Green

    return task

def search_tasks(request):
    search_criteria = request.GET.get("task_name")
    tasks = Task.objects.filter(Name__icontains=search_criteria)
    for task in tasks:
        time_remaining(task)
    context = {'tasks': tasks}
    return render(request, 'Taskly/home.html', context)

@login_required

def create_task(request):
    if request.method == 'GET':
        context = {'form': TaskForm()}
        return render(request, 'Taskly/task_form.html', context)
    
    elif request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.Creator = request.user
            user.save()
            messages.success(request, 'The task has been created successfully.')
            return redirect('home')
        else:
            messages.error(request, 'Please correct the following errors:')
            print(f'Form errors: {form.errors}')
            return render(request, 'Taskly/task_form.html', {'form': form})

@login_required

def edit_task(request, id):
    queryset = Task.objects.filter(Creator=request.user)
    task = get_object_or_404(queryset, id=id)

    if request.method == 'GET':
        context = {'form': TaskForm(instance=task), 'id': id}
        return render(request,'Taskly/task_form.html',context)
    
    elif request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'The task has been updated successfully.')
            return redirect('home')
        else:
            messages.error(request, 'Please correct the following errors:')
            return render(request,'Taskly/task_form.html',{'form':form})
        
@login_required

def delete_task(request, id):
    queryset = Task.objects.filter(Creator=request.user)
    task = get_object_or_404(queryset, pk=id)
    context = {'task': task}    
    
    if request.method == 'GET':
        return render(request, 'Taskly/task_delete.html',context)
    
    elif request.method == 'POST':
        task.delete()
        messages.success(request,  'The task has been deleted successfully.')
        return redirect('home')

@login_required

def complete_task(request, id):
    queryset = Task.objects.filter(Creator=request.user)
    task = get_object_or_404(queryset, id=id,)
    task.Completed = True
    task.save()
    context = {'tasks': queryset}
    return render(request, 'Taskly/task_completed.html', context)

@login_required

def completed_tasks(request):
    tasks = Task.objects.filter(Creator=request.user, Completed=True)
    context = {'tasks': tasks}
    return render(request, 'Taskly/task_completed.html', context)

def home(request):
    # Get query params
    ordering = request.GET.get('ordering', '-DateCreated')  # default: newest first
    completed = request.GET.get('Completed')  # true/false/None
    assessment_task = request.GET.get('AssessmentTask')  # true/false/None
    if request.user.is_authenticated:

        # Start with user's tasks
        tasks = Task.objects.filter(Creator=request.user)

        # Apply filtering if set
        if completed is None:
            tasks = tasks.filter(Completed=False)
        
        if assessment_task == 'true':
            tasks = tasks.filter(AssessmentTask=True)
        elif assessment_task == 'false':
            tasks = tasks.filter(AssessmentTask=False)

        # Apply ordering
        tasks = tasks.order_by(ordering)

        for task in tasks:
            time_remaining(task)

    else:
        tasks = []  # Not logged in? Empty list

    context = {
        'tasks': tasks,
        'current_ordering': ordering,
        'current_completed': completed,
        'AssessmentTask': assessment_task,
    }
    return render(request, 'Taskly/home.html', context)

def detailed_task(request, id):
    task = Task.objects.get(id=id)
    time_remaining(task)
    context = {'task': task}
    return render(request, 'Taskly/detailed.html', context)

def about(request):
    return render(request, 'Taskly/about.html')