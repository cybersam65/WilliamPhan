from datetime import datetime, timedelta
from calendar import HTMLCalendar
from .models import Task
from django.utils.html import escape

class Calendar(HTMLCalendar):
    def __init__(self, year=None, month=None, request=None):
        self.year = year
        self.month = month
        self.request = request
        super(Calendar, self).__init__()

    def formatday(self, day, tasks, request):                                                   #formats calendar days
        task_per_day = tasks.filter(Due__day=day, Completed = False, Creator = request.user)
        task_list = ''.join(f'<li>{escape(task.Name)}</li>' for task in task_per_day)

        today = datetime.today()
        if (day == today.day and self.month == today.month and self.year == today.year):
            return f"<td><span class='today'>{day}</span><ul> {task_list} </ul></td>"
        elif day != 0:
            return f"<td><span class='date'>{day}</span><ul> {task_list} </ul></td>"
        else:
            return "<td></td>"

    def formatweek(self, theweek, tasks, request):                                              #formats calendar weeks
        week = ''.join(self.formatday(d, tasks, request) for d, weekday in theweek)
        return f'<tr> {week} </tr>'

    def formatmonth(self, request, withyear=True):                                              #formats calendar months
        events = Task.objects.filter(Due__year=self.year, Due__month=self.month, Creator = request.user)

        cal = f'<table border="0" cellpadding="0" cellspacing="0" class="calendar">\n'
        cal += f'{self.formatmonthname(self.year, self.month, withyear=withyear)}\n'
        cal += f'{self.formatweekheader()}\n'
        for week in self.monthdays2calendar(self.year, self.month):
            cal += f'{self.formatweek(week, events, request)}\n'
        cal += '</table>'
        return cal
