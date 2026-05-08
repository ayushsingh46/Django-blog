from django import forms 
class TechersForm(forms.Form):
    name = forms.CharField(label_suffix = ":-")
    email = forms.EmailField(label_suffix = ":-")
    phone_number = forms.IntegerField(label_suffix = ":-")
    Bio = forms.CharField(widget=forms.Textarea)
    
    
    """def clean(self):
        cleaned_data = super().clean()
        name = self.cleaned_data['name']
        email = self.cleaned_data['email']
        
        Custom validation
        if name[0] != 's' and name[0] != 'S':
            raise forms.ValidationError('fIRST LETTER SHOULD BE S')
        
        if email[0] != 's' and email[0] != 'S':
            raise forms.ValidationError('fIRST LETTER SHOULD BE S')"""