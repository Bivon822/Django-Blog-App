from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    content = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Write a comment...',
            'rows': 1,
            'style': 'resize:none;'
        }),
        label=''
    )

    class Meta:
        model = Comment
        fields = ['content']