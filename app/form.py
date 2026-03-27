from django.forms import ModelForm

from app.models import AloqaForm


class ContactForm(ModelForm):

    class Meta:
        model = AloqaForm
        fields = '__all__'