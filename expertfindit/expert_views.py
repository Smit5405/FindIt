from django.shortcuts import render,redirect
from django.contrib import messages # used for login function
from adminfindit.models import user,expertuser,usersubscription,expertuserpref,questionkeyword,question,answer,answervote,voted
from adminfindit.models import favouriteanswers,books,videos,wishlist,notification,feedback
from adminfindit.forms import insusersubs,inskeyword,insquestion,insanswer,insbook,insvideo,userform,expertuserform
import random # used for forgot function
from findit import settings # used for forgot function
from django.core.mail import send_mail # used for forgot function
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger # used for pagination
from clientfindit.functions import handle_uploaded_file , handle_profile_image

from datetime import datetime  # Import datetime module

# Create your views here.

def dashboard(request):
    e_id = request.session['eid']
    a=expertuser.objects.get(expert_id=e_id)
    
    q = expertuserpref.objects.filter(expert_id=e_id).values_list('keyword_id', flat=True)
    f = question.objects.filter(keyword_id__in=q)
    
    
    page = request.GET.get('page', 1)
    paginator = Paginator(q, 2)
    try:
        p=paginator.page(page)
    except PageNotAnInteger:
        p=paginator.page(1)
    except EmptyPage:
        p = paginator.page(paginator.num_pages)
    return render(request, 'eindex.html',{'expert_id':e_id,'keyword_id':id,'pref':p,'questions':f,'user':a})

def login(request):
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']

        c = expertuser.objects.filter(email=u, password=p).count()

        if c == 1:

            obj = expertuser.objects.get(email=u,password=p)
            request.session['eid'] = obj.expert_id
            request.session['ename'] = obj.expert_name
            request.session['eemail'] = obj.email
            request.session['eimage'] = obj.expert_img

            if request.POST.get("remember"):
                response = redirect ("/expertfindit/expertdashboard/")
                response.set_cookie("cookie_email", request.POST["username"],3600)
                response.set_cookie("cookie_password", request.POST["password"],3600)
                return response
            return redirect('/expertfindit/expertdashboard/')
        else:
            messages.error(request,"Invalid username or password...")
            return render(request,"elogin.html")

    else:   
        if request.COOKIES.get("cookie_email"):
            return render(request, "elogin.html",
                          {'cookie_email1': request.COOKIES['cookie_email'],
                           'cookie_password1': request.COOKIES['cookie_password']})
        else:
            return render(request,"elogin.html")
        
import sys  # used for insert
def register(request):
    
    if request.method == 'POST':
        print("----------IF------------")
        f = expertuserform(request.POST)
        print("----------------------",f.errors)

        if f.is_valid():
            try:
                f.save()
                return redirect('/expertfindit/expertdashboard/')
            except:
                print("----------------------",sys.exc_info())
    else:   
        print("----------ELSE------------")
        return render(request, 'eregistration.html')
    
def forget(request):
     if request.method == 'POST':
        e = request.POST['username']
        obj = user.objects.filter(email=e).count()
        request.session['efemail'] = e
        if obj == 1:
            otp1 = random.randint(100000, 999999)

            val = user.objects.filter(email=e).update(otp=otp1 , otp_used=0)

            subject = "OTP Verification"
            message = "This otp is used to verify only once "+ str(otp1)
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [e,]

            send_mail(subject , message , email_from , recipient_list)

            return render(request, 'ereset.html')

     else:     
        return render(request,"eforget.html")
    
def reset(request):
    if request.method == 'POST':
        otp1=request.POST['otp']
        e = request.session['efemail']
    
        c = user.objects.filter(email=e,otp=otp1,otp_used=0).count()

        if c == 1:
            p = request.POST['pass']
            cp = request.POST['cpass']

            if p == cp:
                obj = user.objects.filter(email=e).update(password=p)
                return redirect('/expertfindit/expertlogin/')
            
            else:
                messages.error(request,"Password and Confirm Password not match...")
                return render(request, 'ereset.html')
            
        else:
            messages.error(request,"Invalid OTP...")
            return render(request, 'ereset.html')  
        
def questions(request):
    e_id = request.session['eid']
    e = expertuserpref.objects.filter(expert_id=e_id).values_list('keyword_id', flat=True)
    f = question.objects.filter(keyword_id__in=e)
    page = request.GET.get('page', 1)
    paginator = Paginator(f, 5)  
    try:
        p = paginator.page(page)
    except PageNotAnInteger:
        p = paginator.page(1)
    except EmptyPage:
        p = paginator.page(paginator.num_pages)
    return render(request, 'equestions.html',{'expert_id':e_id,'keyword_id':id,'pref':e,'questions':p})




def posans(request,id):
    e_id = request.session['eid']
    if request.method == 'POST':
        # print("------------doc------------",request.POST['answer_doc'])
        current_date = datetime.now().date()

        f=answer(
            question_id_id=id,
            expert_id_id=e_id,
            answer_description=request.POST['answer_description'],
            answer_date=current_date,
            answer_doc=request.POST['answer_doc']
            )
        f.save()
        
        answervote.objects.create(
            answer_id=f,
            positive_vote=0,
            negative_vote=0
            )
        print("------------doc------------",f.answer_doc)
        f.save()
        return redirect('/expertfindit/expertquestions/')
           
    else:   
        q = question.objects.get(question_id=id)
        e = expertuser.objects.all()
        return render(request, 'epostanswers.html',{'questions':q , 'users':e, 'question_id':id, 'expert_id':e_id})    
    

def answers(request):
    e_id = request.session.get('eid')  
      
    e = answer.objects.filter(expert_id=e_id)   
    preferences = expertuserpref.objects.filter(expert_id=e_id).values_list('keyword_id', flat=True)
  
    preferred_questions = question.objects.filter(keyword_id__in=preferences)
   
    page = request.GET.get('page', 1)
    paginator = Paginator(e, 5)  
    try:
        p = paginator.page(page)
    except PageNotAnInteger:
        p = paginator.page(1)
    except EmptyPage:
        p = paginator.page(paginator.num_pages)

    return render(request, 'eanswers.html',{'answers': p,'preferred_questions': preferred_questions})

# def expert_pro(request):
#     e = request.session['eid']
    
#     a=expertuser.objects.get(expert_id=e)
      
#     if request.method == 'POST':
       
#        u = request.POST['username']
#        p = request.POST['password']
#        em = request.POST['email']
#        c = request.POST['contact']
#        y = request.POST['year']
#        i = request.FILES['expert_img']
#        handle_profile_image(i)
#        expertuser.objects.filter(expert_id=e).update(expert_name=u,password=p,email=em,contact=c,year_of_experience=y,expert_img=i)
#        messages.success(request,"Profile updated successfully...")
    
#        return redirect('/expertfindit/expertpro/')
    

#     return render(request, "eprofile.html", {'id': e,'user':a})
def expert_pro(request):
    e = request.session['eid']
    a = expertuser.objects.get(expert_id=e)

    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']
        em = request.POST['email']
        c = request.POST['contact']
        y = request.POST['year']

        
        i = request.FILES.get('expert_img', None)

        if i:
            handle_profile_image(i)
            expertuser.objects.filter(expert_id=e).update(
                expert_name=u,
                password=p,
                email=em,
                contact=c,
                year_of_experience=y,
                expert_img=i
            )
        else:
            expertuser.objects.filter(expert_id=e).update(
                expert_name=u,
                password=p,
                email=em,
                contact=c,
                year_of_experience=y
                
            )

        messages.success(request, "Profile updated successfully...")
        return redirect('/expertfindit/expertpro/')

    return render(request, "eprofile.html", {'id': e, 'user': a})


    
def logout(request):

    try:
        del request.session['eid']
        del request.session['ename']
        del request.session['eemail']
    except:
        pass
    return redirect('/expertfindit/expertlogin/')

def viewnotification(request):
    e_id = request.session['eid']
    n = notification.objects.filter(expert_id=e_id).order_by('-notification_date')[:4]
    print("--------------ajax------------------",n)
    return render(request,"enotification.html",{'notification':n,'expert_id':e_id})

def ereport(request):
    e_id = request.session['eid']
    k = expertuserpref.objects.filter(expert_id=e_id)
    if request.method == 'POST':
        k1 = request.POST['keyword']
        print("-------------k1----------",k1)
        ke = answer.objects.filter(expert_id=e_id,question_id__keyword_id=k1)
        return render(request,"ereport.html",{'eans':ke,'pref':k,'expert_id':e_id})
    else:
        e = answer.objects.filter(expert_id=e_id)
        return render(request,"ereport.html",{'eans':e,'pref':k,'expert_id':e_id})
    

def enotification(request):
    if 'eid' in request.session:
        e_id = request.session['eid']
        keyword_preferences = expertuserpref.objects.filter(expert_id=e_id).values_list('keyword_id', flat=True)

        notifications = notification.objects.filter(
            expert_id=e_id,
        ).order_by('-notification_date')

        return render(request, "enotif.html", {'notifications': notifications})
    else:
        return redirect('/expertfindit/expertlogin/')
    

def keywordpref(request):
    e_id = request.session['eid']
    k = expertuserpref.objects.filter(expert_id=e_id)
    
    return render(request, "keypref.html", {'pref': k,'expert_id':e_id})