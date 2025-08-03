from django import forms


# yha class k nad jo nam diya ja rha usi nam ko views m use krna h
class userForm(forms.Form):
    num1 = forms.CharField(label='Number 1' , widget=forms.TextInput(attrs={'class':'form-control'}))   # yha pr num1 jo h use views m as input liya jayega
    num2 = forms.CharField(label='Number 2' , widget=forms.TextInput(attrs={'class':'form-control'}))
    