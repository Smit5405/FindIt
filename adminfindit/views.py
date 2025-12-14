from django.shortcuts import render , redirect
from adminfindit.models import user,expertuser,usersubscription,expertuserpref,questionkeyword,question,answer,answervote
from adminfindit.models import favouriteanswers,books,videos,wishlist,notification,feedback
from adminfindit.forms import insusersubs,inskeyword,insquestion,insanswer,insbook,insvideo
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from clientfindit.functions import handle_uploaded_file , handle_profile_image

# Create your views here.
from django.contrib import messages # used for login function
import random # used for forgot function
from findit import settings # used for forgot function
from django.core.mail import send_mail # used for forgot function
from django.db import connection
from django.http import JsonResponse
from django.views.generic import View
from rest_framework.views import APIView
from rest_framework.response import Response

def login(request):
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']

        c = user.objects.filter(email=u, password=p).count()

        if c == 1:

            obj = user.objects.get(email=u,password=p)
            request.session['id'] = obj.user_id
            request.session['name'] = obj.user_name
            request.session['email'] = obj.email
            request.session['uimage'] = obj.user_img

            if request.POST.get("remember"):
                response = redirect ("/dashboard/")
                response.set_cookie("cookie_email", request.POST["username"],3600)
                response.set_cookie("cookie_password", request.POST["password"],3600)
                return response
            return redirect('/dashboard/')
        else:
            messages.error(request,"Invalid username or password...")
            return render(request,"login.html")

    else:   
        if request.COOKIES.get("cookie_email"):
            return render(request, "login.html",
                          {'cookie_email1': request.COOKIES['cookie_email'],
                           'cookie_password1': request.COOKIES['cookie_password']})
        else:
            return render(request,"login.html")


def forget(request):
     if request.method == 'POST':
        e = request.POST['username']
        obj = user.objects.filter(email=e).count()
        request.session['temail'] = e
        if obj == 1:
            otp1 = random.randint(100000, 999999)

            val = user.objects.filter(email=e).update(otp=otp1 , otp_used=0)

            subject = "OTP Verification"
            message = "This otp is used to verify only once "+ str(otp1)
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [e,]

            send_mail(subject , message , email_from , recipient_list)

            return render(request, 'reset.html')

     else:     
        return render(request,"forget.html")
    
def reset(request):
    if request.method == 'POST':
        otp1=request.POST['otp']
        e = request.session['temail']
    
        c = user.objects.filter(email=e,otp=otp1,otp_used=0).count()

        if c == 1:
            p = request.POST['pass']
            cp = request.POST['cpass']

            if p == cp:
                obj = user.objects.filter(email=e).update(password=p)
                return redirect('/login/')
            
            else:
                messages.error(request,"Password and Confirm Password not match...")
                return render(request, 'reset.html')
            
        else:
            messages.error(request,"Invalid OTP...")
            return render(request, 'reset.html')  


def dashboard(request):
    
    if 'id' in request.session:
        e = request.session['id']
    
        a=user.objects.get(user_id=e)

        q = question.objects.all().order_by('-question_date')
        
        page = request.GET.get('page', 1)
        paginator = Paginator(q, 4)
        try:
            p=paginator.page(page)
        except PageNotAnInteger:
            p=paginator.page(1)
        except EmptyPage:
            p = paginator.page(paginator.num_pages)
        return render(request, 'index.html', {'questions': p,'user':a})
    else:
        return redirect('/login/')


def showsubscription(request):
    if 'id' in request.session:
        e = usersubscription.objects.all()
        return render(request,"usersubscription.html",{'usersubscription':e})
    else:
        return redirect('/login/')

def delsubscription(request,id):
    if 'id' in request.session:
        s = usersubscription.objects.filter(subscription_id=id)
        s.delete()  
        return redirect('/showsubscription/')
    else:
        return redirect('/login/')

def showusers(request):
    if 'id' in request.session:
        e = user.objects.all()
        return render(request,"users.html",{'user':e})
    else:
        return redirect('/login/')

def showexpertusers(request):
    if 'id' in request.session:
        e = expertuser.objects.all()
        return render(request,"expertusers.html",{'expertuser':e})
    else:
        return redirect('/login/')

def showexpertpref(request):
    if 'id' in request.session:
        e = expertuserpref.objects.all()
        return render(request,"expertuserpref.html",{'expertuserpref':e})
    else:
        return redirect('/login/')
    
def showkeywords(request):
    if 'id' in request.session:
        e = questionkeyword.objects.all()
        return render(request,"keywords.html",{'keywords':e})
    else:
        return redirect('/login/')

def delkeywords(request,id):
    if 'id' in request.session:
        k = questionkeyword.objects.filter(keyword_id=id)
        k.delete()
        return redirect('/showkeywords/')
    else:
        return redirect('/login/')

def showquestions(request):
    if 'id' in request.session:
        e = question.objects.all()
        return render(request,"questions.html",{'questions':e})
    else:
        return redirect('/login/')

def delquestions(request,id):
    if 'id' in request.session:
        q = question.objects.filter(question_id=id)
        q.delete()
        return redirect('/showquestions/')
    else:
        return redirect('/login/')

def showanswers(request):
    if 'id' in request.session:
        e = answer.objects.all()
        return render(request,"answers.html",{'answers':e})
    else:
        return redirect('/login/')

def delanswers(request,id):
    if 'id' in request.session:
        a = answer.objects.filter(answer_id=id)
        a.delete()
        return redirect('/showanswers/')
    else:
        return redirect('/login/')

def showanswervote(request):
    if 'id' in request.session:
        e = answervote.objects.all()
        return render(request,"answervote.html",{'vote':e})
    else:
        return redirect('/login/')

def showfavanswers(request):
    if 'id' in request.session:
        e = favouriteanswers.objects.all()
        return render(request,"favanswers.html",{'fav':e})
    else:
        return redirect('/login/')

def showbooks(request):
    if 'id' in request.session:
        e = books.objects.all()
        return render(request,"books.html",{'books':e})
    else:
        return redirect('/login/')

def delbooks(request,id):
    if 'id' in request.session:
        b = books.objects.filter(books_id=id)
        b.delete()
        return redirect('/showbooks/')
    else:
        return redirect('/login/')

def showvideos(request):
    if 'id' in request.session:
        e = videos.objects.all()
        return render(request,"videos.html",{'videos':e})
    else:
        return redirect('/login/')

def delvideos(request,id):
    if 'id' in request.session:
        v = videos.objects.filter(videos_id=id)
        v.delete()
        return redirect('/showvideos/')
    else:
        return redirect('/login/')

def showwishlist(request):
    if 'id' in request.session:
        e = wishlist.objects.all()
        return render(request,"wishlist.html",{'wishlist':e})
    else:
        return redirect('/login/')

def shownotifications(request):
    if 'id' in request.session:
        e = notification.objects.all()
        return render(request,"notifications.html",{'notifications':e})
    else:
        return redirect('/login/')

def showfeedback(request):
    if 'id' in request.session:
        e = feedback.objects.all()
        return render(request,"feedback.html",{'feedback':e})
    else:
        return redirect('/login/')

def delfeedback(request, id):
    if 'id' in request.session:
        f = feedback.objects.filter(feedback_id=id)
        f.delete()
        return redirect('/showfeedback/')
    else:
        return redirect('/login/')

import sys
def inssubs(request):
    if 'id' in request.session:
        if request.method == 'POST':
            f = insusersubs(request.POST)
            print ("------------------------",f.errors)
            
            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showsubscription/')
                except:
                    print ("------------------------",sys.exc_info())
        else:
                return render(request,"insertsubs.html")
    else:
        return redirect('/login/')

def inskeywords(request):
    if 'id' in request.session:
        if request.method == 'POST':    
            f = inskeyword(request.POST)
            print ("------------------------",f.errors)
            
            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showkeywords/')
                except:
                    print ("------------------------",sys.exc_info())
        else:
                return render(request,"inskeywords.html")
    else:
        return redirect('/login/')
        
def insquestions(request):
    if 'id' in request.session:
        if request.method == 'POST':
            f = insquestion(request.POST)
            print ("------------------------",f.errors)
            
            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showquestions/')
                except:
                    print ("------------------------",sys.exc_info())
        else:
                keywords = questionkeyword.objects.all()
                users = user.objects.all()
                return render(request,"insquestions.html", {'keywords': keywords , 'users': users})
    else:
        return redirect('/login/')
        
def insanswers(request):
    if 'id' in request.session:
        if request.method == 'POST':
            # print("------------IF------------",)
            f = insanswer(request.POST)
            print ("------------------------",f.errors)
            
            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showanswers/')
                except:
                    print ("------------------------",sys.exc_info())
        else:
                # print ("------ELSE----------") 
                questions = question.objects.all()
                users = user.objects.all()
                expertusers = expertuser.objects.all()
                return render(request,"insanswers.html", {'questions': questions , 'users': users , 'expertusers': expertusers})
    else:
        return redirect('/login/')


def insbooks(request):
    if 'id' in request.session:
        if request.method == 'POST':
            f = insbook(request.POST)
            print ("------------------------",f.errors)
            
            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showbooks/')
                except:
                    print ("------------------------",sys.exc_info())
        else:
                return render(request,"insbooks.html")
    else:
        return redirect('/login/')
        
        
def insvideos(request):
    if 'id' in request.session:
        if request.method == 'POST':
            print("-------------IF-----------",)
            f = insvideo(request.POST)
            print ("------------------------",f.errors)
            
            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showvideos/')
                except:
                    print ("------------------------",sys.exc_info())
        else:
                print("------ELSE--------")
                return render(request,"insvideos.html")
    else:
        return redirect('/login/')
        
def upsubs(request,id):
    if 'id' in request.session:
        e = usersubscription.objects.get(subscription_id=id)
        if request.method == 'POST':
            
            f =insusersubs(request.POST, instance=e)
            print("----------------------",f.errors)

            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showsubscription/')
                except:
                    print("----------------------",sys.exc_info())
        else:    
        
            return render(request,"upsubs.html",{'subs':e})
    else:
        return redirect('/login/')
    
def upkeywords(request,id):
    if 'id' in request.session:
        e = questionkeyword.objects.get(keyword_id=id)
        if request.method == 'POST':
            f =inskeyword(request.POST, instance=e)
            print("----------------------",f.errors)

            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showkeywords/')
                except:
                    print("----------------------",sys.exc_info())
        else:    
        
            return render(request,"upkeywords.html",{'key':e})
    else:
        return redirect('/login/')
    
def upquestions(request,id):
    if 'id' in request.session:
        e = question.objects.get(question_id=id)
        if request.method == 'POST':
            f =insquestion(request.POST, instance=e)
            print("----------------------",f.errors)

            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showquestions/')
                except:
                    print("----------------------",sys.exc_info())
        else:       
        
            keywords = questionkeyword.objects.all()
            users = user.objects.all()
            return render(request,"upquestions.html", {'keywords': keywords , 'users': users,'que':e})
    else:
        return redirect('/login/')
    
def upanswers(request,id):
    if 'id' in request.session:
        e = answer.objects.get(answer_id=id)
        if request.method == 'POST':
            print("------------IF-------------")
            f =insanswer(request.POST, instance=e)
            print("----------------------",f.errors)

            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showanswers/')
                except:
                    print("----------------------",sys.exc_info())
        else:    
            print("-------------ELSE--------------")
            questions = question.objects.all()
            users = user.objects.all()
            expertusers = expertuser.objects.all()
            return render(request,"upanswers.html", {'questions': questions , 'users': users , 'expertusers': expertusers,'ans':e})
    else:
        return redirect('/login/')
    
def upbooks(request,id):
    if 'id' in request.session:
        e = books.objects.get(books_id=id)
        if request.method == 'POST':
            f =insbook(request.POST, instance=e)
            print("----------------------",f.errors)

            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showbooks/')
                except:
                    print("----------------------",sys.exc_info())
        else:    
            
            return render(request,"upbooks.html",{'book':e})
    else:
        return redirect('/login/')
    
def upvideos(request,id):
    if 'id' in request.session:
        e = videos.objects.get(videos_id=id)
        if request.method == 'POST':
            f =insvideo(request.POST, instance=e)
            print("----------------------",f.errors)

            if f.is_valid():
                try:
                    f.save()
                    return redirect('/showvideos/')
                except:
                    print("----------------------",sys.exc_info())
        else:    
        
            return render(request,"upvideos.html",{'video':e})
    else:
        return redirect('/login/')
    
def logout(request):
    try:
        del request.session['id']
        del request.session['name']
        del request.session['email']
    except:
        pass
    return redirect('/login/')

def report1(request):
    if 'id' in request.session:
        sql = "SELECT 1 as question_id, k.keyword_name as keyword , COUNT(q.question_id) as total FROM question q join questionkeyword k where q.keyword_id_id = k.keyword_id GROUP by q.keyword_id_id;"
        e = question.objects.raw(sql)

        return render(request,"report1.html",{'ques':e})
    else:
        return render('/login/')
    
def report2(request):
    if 'id' in request.session:
        k = questionkeyword.objects.all()
        if request.method == 'POST':
            k1 = request.POST['keyword']
            ke = expertuserpref.objects.filter(keyword_id=k1)
            return render(request,"report2.html",{'euser':ke,'keyword':k})
        else:
            e = expertuserpref.objects.all()
            return render(request,"report2.html",{'euser':e,'keyword':k})
    else:
        return redirect('/login/')
    
def report3(request):
    if 'id' in request.session:
        k = question.objects.all()
        if request.method == 'POST':
            d = request.POST['date']
            k1 = question.objects.filter(question_date=d)

            return render(request,"report3.html",{'question':k1})
        
        else:
            e = question.objects.all()
            return render(request,"report3.html",{'question':k})
    else:
        return redirect('/login/')
    
class HomeView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "index2.html")


class ProjectChart(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request, format=None):
        cursor = connection.cursor()
        cursor.execute("SELECT k.keyword_name as keyword , COUNT(q.question_id) as total FROM question q join questionkeyword k where q.keyword_id_id = k.keyword_id GROUP by q.keyword_id_id;")
        qs = cursor.fetchall()
        print("+++++++++++=")
        labels = []
        default_items = []
        for item in qs:
            labels.append(item[0])
            default_items.append(item[1])

        data = {
            "labels": labels,
            "default": default_items,
        }
        return Response(data)
    

# def admin_pro(request):
#     e = request.session['id']
    
#     a=user.objects.get(user_id=e)
    
#     if request.method == 'POST':
#        u = request.POST['username']
#        p = request.POST['password']
#        em = request.POST['email']
#        c = request.POST['contact']
#        i = request.FILES['user_img']
#        handle_profile_image(i)
#        user.objects.filter(user_id=e).update(user_name=u,password=p,email=em,user_contact=c,user_img=i)
#        print("-------------handle file------------")
#        messages.success(request,"Profile updated successfully...")
#        return redirect('/adminpro/')
   
       
    
    
#     return render(request, "adprofile.html", {'id': e,'user':a})

def admin_pro(request):
    e = request.session['id']
    
    a = user.objects.get(user_id=e)

    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']
        em = request.POST['email']
        c = request.POST['contact']

        i = request.FILES.get('user_img', None)

        if i:
            handle_profile_image(i)
            user.objects.filter(user_id=e).update(
                user_name=u,
                password=p,
                email=em,
                user_contact=c,
                user_img=i
            )
        else:
            user.objects.filter(user_id=e).update(
                user_name=u,
                password=p,
                email=em,
                user_contact=c
                
            )

        print("-------------handle file------------")
        messages.success(request, "Profile updated successfully...")
        return redirect('/adminpro/')

    return render(request, "adprofile.html", {'id': e, 'user': a})
