from django.db import models

# Create your models here.
class usersubscription(models.Model):
    subscription_id = models.AutoField(primary_key=True)
    subscription_name = models.CharField(max_length=50)
    amount = models.IntegerField()
    durations_descriptions = models.CharField(max_length=200 , null=True)

    class Meta:
        db_table = "subscriptions"


class user(models.Model):
    user_id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=50)
    user_contact = models.CharField(max_length=50)
    email = models.CharField(max_length=50 , unique=True)
    password = models.CharField(max_length=50)
    otp = models.CharField(max_length=6, null=True)
    otp_used = models.IntegerField(null=True)
    is_admin = models.IntegerField(null=True)
    subscription_id = models.ForeignKey(usersubscription, null=True ,on_delete=models.SET_NULL)
    user_img = models.CharField(max_length=100)

    class Meta:
        db_table = "user"

class expertuser(models.Model):
    expert_id = models.AutoField(primary_key=True)
    expert_name = models.CharField(max_length=50)
    email = models.CharField(max_length=50 , unique=True)
    password = models.CharField(max_length=50)
    contact = models.CharField(max_length=50)
    year_of_experience = models.IntegerField(null=True)
    expert_img = models.CharField(max_length=100)

    class Meta:
        db_table = "expertuser"

class questionkeyword(models.Model):
    keyword_id = models.AutoField(primary_key=True)
    keyword_name = models.CharField(max_length=50)
    description = models.CharField(max_length=200 , null=True)

    class Meta:
        db_table = "questionkeyword"

class expertuserpref(models.Model):  # Exper_user_preference
    preference_id = models.AutoField(primary_key=True)
    expert_id = models.ForeignKey(expertuser, null=True ,on_delete=models.SET_NULL)
    keyword_id = models.ForeignKey(questionkeyword, null=True ,on_delete=models.SET_NULL)

    class Meta:
        db_table = "expertuserpref"

class question(models.Model):
    question_id = models.AutoField(primary_key=True)
    keyword_id = models.ForeignKey(questionkeyword, null=True, on_delete=models.SET_NULL)
    user_id = models.ForeignKey(user, null=True, on_delete=models.SET_NULL)
    description = models.CharField(max_length=200 , null=True)
    question_date = models.DateField(null=True)
    question_doc = models.CharField(max_length=100,null=True)

    class Meta:
        db_table = "question"

class answer(models.Model):
    answer_id = models.AutoField(primary_key=True)
    question_id = models.ForeignKey(question, null=True ,on_delete=models.SET_NULL)
    user_id = models.ForeignKey(user, null=True, on_delete=models.SET_NULL)
    expert_id = models.ForeignKey(expertuser, null=True ,on_delete=models.SET_NULL)
    answer_description = models.CharField(max_length=50 , null=True)
    answer_date = models.DateField(null=True)
    answer_doc = models.CharField(max_length=100, null=True)    

    class Meta:
        db_table = "answer"

class answervote(models.Model):
    answer_vote_id = models.AutoField(primary_key=True)
    answer_id = models.ForeignKey(answer, null=True ,on_delete=models.SET_NULL)
    positive_vote = models.IntegerField(null=True)
    negative_vote = models.IntegerField(null=True)

    class Meta:
        db_table = "answervote"

class favouriteanswers(models.Model):
    favouriteanswers_id = models.AutoField(primary_key=True)
    answer_id = models.ForeignKey(answer, null=True ,on_delete=models.SET_NULL)
    user_id = models.ForeignKey(user, null=True, on_delete=models.SET_NULL)

    class Meta:
        db_table = "favouriteanswers"

class books(models.Model):
    books_id = models.AutoField(primary_key=True)
    books_name = models.CharField(max_length=50)
    description = models.CharField(max_length=200 , null=True)
    cover_img = models.CharField(max_length=100)


    class Meta:
        db_table = "books"

class videos(models.Model):
    videos_id = models.AutoField(primary_key=True)
    video_name = models.CharField(max_length=50)
    description = models.CharField(max_length=200 , null=True)
    video_link = models.CharField(max_length=100 , null=True)
    uploaded_date = models.DateField(null=True)

    class Meta:
        db_table = "videos"

class wishlist(models.Model):
    wishlist_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(user, null=True ,on_delete=models.SET_NULL)
    books_id = models.ForeignKey(books, null=True ,on_delete=models.SET_NULL)

    class Meta:
        db_table = "wishlist"

class notification(models.Model):
    notification_id = models.AutoField(primary_key=True)
    notification_description = models.CharField(max_length=200 , null=True)
    notification_date = models.DateField(null=True)
    user_id = models.ForeignKey(user, null=True ,on_delete=models.SET_NULL)
    expert_id = models.ForeignKey(expertuser, null=True , on_delete=models.SET_NULL)
    question_id = models.ForeignKey(question, null=True , on_delete=models.SET_NULL)

    class Meta:
        db_table = "notification"

class feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(user, null=True ,on_delete=models.SET_NULL)
    description = models.CharField(max_length=200 , null=True)
    feedback_date = models.DateField(null=True)

    class Meta:
        db_table = "feedback"
        
class voted(models.Model):
    voted_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(user, null=True ,on_delete=models.SET_NULL)
    answer_id = models.ForeignKey(answer, null=True ,on_delete=models.SET_NULL)
    vote_type = models.IntegerField(null=True)
    class Meta:
        db_table = "voted"