
from django import forms
from .models import Task


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'is_completed']

        widgets = {
            'title': forms.TextInput(),
            'description': forms.Textarea(),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'is_completed': forms.CheckboxInput(),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if not title or not title.strip():
            raise forms.ValidationError(
                "Title cannot be empty."
            )

        return title
