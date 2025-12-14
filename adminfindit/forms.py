from django import forms
from adminfindit.models import usersubscription,questionkeyword,question,answer,books,videos,user,expertuser

class insusersubs(forms.ModelForm):
    class Meta:
        model = usersubscription
        fields = ['subscription_name', 'amount' , 'durations_descriptions']
        
class inskeyword(forms.ModelForm):
    class Meta:
        model = questionkeyword
        fields = ['keyword_name', 'description']
        
class insquestion(forms.ModelForm):
    class Meta:
        model = question
        fields = ['keyword_id', 'user_id', 'description', 'question_date' , 'question_doc']
        
        
class insanswer(forms.ModelForm):
    class Meta:
        model = answer
        fields = ['question_id', 'user_id', 'expert_id', 'answer_description', 'answer_date' , 'answer_doc']
        
class insbook(forms.ModelForm):
    class Meta:
        model = books
        fields = ['books_name', 'description' , 'cover_img']
        
class insvideo(forms.ModelForm):
    class Meta:
        model = videos
        fields = ['video_name', 'description' , 'video_link' ,'uploaded_date']
        
class userform(forms.ModelForm):
    class Meta:
        model = user
        fields = ['user_name', 'user_contact','email', 'password']
        
class expertuserform(forms.ModelForm):
    class Meta:
        model = expertuser
        fields = ['expert_name','email', 'password','contact', 'year_of_experience']