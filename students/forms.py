from django import forms

from students.models import Student


class StudentForm(forms.ModelForm):
    gender = forms.ChoiceField(
        choices=[
            ('', 'Select gender'),
            *Student._meta.get_field('gender').choices,
        ],
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Gender',
    )

    class Meta:
        model = Student
        fields = (
            'roll_number',
            'student_name',
            'age',
            'gender',
            'department',
            'email',
            'phone',
            'marks',
        )
        labels = {
            'roll_number': 'Roll Number',
            'student_name': 'Student Name',
            'age': 'Age',
            'department': 'Department',
            'email': 'Email Address',
            'phone': 'Phone Number',
            'marks': 'Marks',
        }
        widgets = {
            'roll_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. STU-001',
                },
            ),
            'student_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter the student name',
                },
            ),
            'age': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter the student age',
                    'min': 0,
                },
            ),
            'department': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Computer Science',
                },
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'name@example.com',
                },
            ),
            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. +1 555 123 4567',
                },
            ),
            'marks': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter marks from 0 to 100',
                    'min': 0,
                    'max': 100,
                    'step': '0.01',
                },
            ),
        }