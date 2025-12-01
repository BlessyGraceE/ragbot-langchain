from django import forms
from .models import ClientProfile, DietaryGuidelines


class ClientProfileForm(forms.ModelForm):
    """Form for client health and dietary information"""
    class Meta:
        model = ClientProfile
        fields = ['name', 'age', 'health_conditions', 'allergies', 'fitness_goals', 'current_diet']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Client name'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Age'
            }),
            'health_conditions': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'e.g., Diabetes, Hypertension, etc.'
            }),
            'allergies': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'e.g., Peanuts, Gluten, Shellfish, etc.'
            }),
            'fitness_goals': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'e.g., Weight loss, Muscle gain, Endurance'
            }),
            'current_diet': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe current eating habits and typical daily meals'
            }),
        }


class DietaryGuidelinesForm(forms.ModelForm):
    """Form for uploading dietary guidelines"""
    class Meta:
        model = DietaryGuidelines
        fields = ['title', 'content', 'pdf_file', 'category']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Diabetic Diet Guidelines'
            }),
            'category': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Diabetes, Weight Loss, Sports'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Optional: Paste dietary guidelines content here (or upload PDF)'
            }),
            'pdf_file': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf',
                'placeholder': 'Upload PDF file'
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        content = cleaned_data.get('content', '').strip()
        pdf_file = cleaned_data.get('pdf_file')
        
        # Check if file was actually uploaded
        # For new uploads, pdf_file will be an UploadedFile object
        # For existing records, it might be a string path
        has_file = False
        if pdf_file:
            # Check if it's a new file upload (has name attribute)
            if hasattr(pdf_file, 'name') and pdf_file.name:
                has_file = True
            # Or if it's an existing file path (string)
            elif isinstance(pdf_file, str) and pdf_file:
                has_file = True
        
        # At least one of content or pdf_file must be provided
        if not content and not has_file:
            raise forms.ValidationError(
                "Please provide either text content or upload a PDF file."
            )
        
        return cleaned_data
    
    def clean_pdf_file(self):
        """Validate PDF file if provided"""
        pdf_file = self.cleaned_data.get('pdf_file')
        
        if pdf_file:
            # Check file extension
            if hasattr(pdf_file, 'name'):
                if not pdf_file.name.lower().endswith('.pdf'):
                    raise forms.ValidationError("Please upload a PDF file (.pdf extension required).")
        
        return pdf_file

