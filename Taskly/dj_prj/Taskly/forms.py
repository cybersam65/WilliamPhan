from django.forms import ModelForm, DateInput
from django.utils import timezone
from .models import Task
from django import forms

now = timezone.now().strftime('%Y-%m-%dT%H:%M')

class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ['Name','Description', 'Due', 'TimeAllocated', 'Importance', 'AssessmentTask']
        labels = {
            'Due': 'Due Date',
            'TimeAllocated': 'Time Allocated (hours)',
            'Importance': 'Importance (1-10)',
            'AssessmentTask': 'Assessment Task',
        }

        widgets = {
            'Due': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control', 'min': now}),
            'Importance': forms.NumberInput(attrs={
            'type': 'range',   # Makes it a slider
            'min': '1',        # Minimum value
            'max': '10',       # Maximum value
            'step': '1',       # Increment steps
            'class': 'form-range'})
        }

    def clean(self):
        cleaned_data = super().clean()
        due_date = cleaned_data.get('Due')
        now = timezone.now()
        if due_date and due_date < now:
            self.add_error('Due', "Due date cannot be in the past.")

