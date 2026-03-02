from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'
        labels = {
            'isbn': 'ISBN Number'
        }
        widgets = {
            'author': forms.TextInput(attrs={'placeholder': 'Enter author name'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

    # Validation
    def clean_available_copies(self):
        copies = self.cleaned_data.get('available_copies')
        if copies < 0:
            raise forms.ValidationError("Available copies cannot be negative.")
        return copies