from django import forms
from .models import Member

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

    def clean(self):
        cleaned_data = super().clean()
        membership_id = cleaned_data.get('membership_id')

        if membership_id and not membership_id.startswith("LIB"):
            raise forms.ValidationError(
                "Membership ID must start with 'LIB'."
            )
        return cleaned_data