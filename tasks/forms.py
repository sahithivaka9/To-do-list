from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "What needs to get done?",
                    "maxlength": 200,
                    "autofocus": True,
                    "aria-label": "Task title",
                }
            )
        }
