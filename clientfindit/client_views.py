from django.shortcuts import render,redirect
from django.contrib import messages # used for login function
from adminfindit.models import user,expertuser,usersubscription,expertuserpref,questionkeyword,question,answer,answervote,voted
from adminfindit.models import favouriteanswers,books,videos,wishlist,notification,feedback
from adminfindit.forms import insusersubs,inskeyword,insquestion,insanswer,insbook,insvideo,userform
# from clientfindit.functions import handle_upload_file # used for uploadimg function
# from django.http import HttpResponse # used for uploadimg function

import random # used for forgot function
from findit import settings # used for forgot function
from django.core.mail import send_mail # used for forgot function

from datetime import datetime  # Import datetime module
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from clientfindit.functions import handle_uploaded_file , handle_profile_image
# Create your views here.


def load_menu(request):
     print("------------load_menu------------")
     c = questionkeyword.objects.all()

     return render(request, 'test.html', {'questionkeyword':c})


def dashboard(request):
    k=questionkeyword.objects.all()
    e=question.objects.all().order_by('-question_date')[:6]
    a=expertuser.objects.all()
    f=feedback.objects.all()
    b = usersubscription.objects.all()


    return render(request, 'cindex.html',{'keyword':k,'questions':e,'experts':a,'feedback':f,'subs':b})
    

def login(request):

    if request.method == 'POST':
        print("-----------------POST------------")
        u = request.POST['username']
        p = request.POST['password']

        c = user.objects.filter(email=u, password=p).count()

        if c == 1:

            obj = user.objects.get(email=u,password=p)
            request.session['cid'] = obj.user_id
            request.session['cname'] = obj.user_name
            request.session['subscription'] = obj.subscription_id_id
            request.session['cemail'] = obj.email

            print("-------------------subscription-----------",obj.subscription_id_id)
            if request.POST.get("remember"):
                response = redirect ("/clientfindit/clientdashboard/")
                response.set_cookie("cookie_email", request.POST["username"],3600)
                response.set_cookie("cookie_password", request.POST["password"],3600)
                return response
            return redirect('/clientfindit/clientdashboard/')
        else:
            messages.error(request,"Invalid username or password...")
            return render(request,"clogin.html")

    else:   
        if request.COOKIES.get("cookie_email"):
            return render(request, "clogin.html",
                        {'cookie_email1': request.COOKIES['cookie_email'],
                        'cookie_password1': request.COOKIES['cookie_password']})
        else:
            return render(request,"clogin.html")
import sys  # used for insert
def register(request): 
    if request.method == 'POST':
        print("----------IF------------")
        f = userform(request.POST)
        print("----------------------",f.errors)

        if f.is_valid():
            try:
                f.save()
                return redirect('/clientfindit/clientdashboard/')
            except:
                print("----------------------",sys.exc_info())
    else:   
        print("----------ELSE------------")
        subs = usersubscription.objects.all()
        return render(request, 'cregistration.html',{'subs':subs})

def forget(request):
    if request.method == 'POST':
        e = request.POST['username']
        obj = user.objects.filter(email=e).count()
        request.session['cfemail'] = e
        if obj == 1:
            otp1 = random.randint(100000, 999999)

            val = user.objects.filter(email=e).update(otp=otp1 , otp_used=0)

            subject = "OTP Verification"
            message = "This otp is used to verify only once "+ str(otp1)
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [e,]

            send_mail(subject , message , email_from , recipient_list)

            return render(request, 'creset.html')

    else:     
        return render(request,"cforget.html")
        
def reset(request):
        if request.method == 'POST':
            otp1=request.POST['otp']
            e = request.session['cfemail']
            
            
        
            c = user.objects.filter(email=e,otp=otp1,otp_used=0).count()

            if c == 1:
                p = request.POST['pass']
                cp = request.POST['cpass']

                if p == cp:
                    obj = user.objects.filter(email=e).update(password=p)
                    return redirect('/clientfindit/clientlogin/')
                
                else:
                    messages.error(request,"Password and Confirm Password not match...")
                    return render(request, 'creset.html')
                
            else:
                messages.error(request,"Invalid OTP...")
                return render(request, 'creset.html')
            
def questions(request,id=0):
        
        a=questionkeyword.objects.all()
        if id == 0: 
            e = question.objects.all()

        else:
            e = question.objects.filter(keyword_id=id)
             
        page = request.GET.get('page', 1)
        paginator = Paginator(e, 2)
        try:
            p=paginator.page(page)
        except PageNotAnInteger:
            p=paginator.page(1)
        except EmptyPage:
            p = paginator.page(paginator.num_pages)
            
        return render(request, 'cquestions.html',{'questions':p,'keyword':a})

def answers(request,id):
        q=question.objects.get(question_id=id)
        e = answer.objects.filter(question_id=id)
        v = answervote.objects.all()
        u_id = request.session['cid']
        
        
        obj=voted.objects.filter(user_id_id=u_id)
        alist=[]
        votetype=[]
        ansvote={}
        for data in obj:
            alist.append(data.answer_id_id)
            votetype.append(data.vote_type)
            ansvote[data.answer_id_id]=data.vote_type
        print(alist)
        print(votetype)
        print(ansvote)
        
        
        
        page = request.GET.get('page', 1)
        paginator = Paginator(e, 2)
        try:
            p=paginator.page(page)
        except PageNotAnInteger:
            p=paginator.page(1)
        except EmptyPage:
            p = paginator.page(paginator.num_pages)
        
        return render(request, 'canswers.html',{'answers':p, 'votes':v, 'questions':id, 'usercount':alist,'type':votetype,'dict':ansvote,'q':q})

from datetime import date
def postanswers(request,id):
        u_id = request.session['cid']
        if request.method == 'POST':
            # print("------------doc------------",request.POST['answer_doc'])
            if 'question_doc' in request.FILES:
                doc = request.FILES['answer_doc']
                handle_uploaded_file(doc)
                print("------------doc------------",doc)
            else:
                doc = None
            current_date = datetime.now().date()
            f=answer(
                question_id_id=id,
                user_id_id=u_id,
                answer_description=request.POST['answer_description'],
                answer_date=current_date,
                answer_doc=doc
                )
            
            f.save()
            
            answervote.objects.create(
            answer_id=f,
            positive_vote=0,
            negative_vote=0
            )

            d = date.today()
            if request.session['subscription'] != None:
                key = f.question_id_id
                e = expertuserpref.objects.filter(keyword_id=key)
                for i in e:
                    n = notification(notification_description="New Answer Post by user",notification_date=d,expert_id_id=i.expert_id_id)
                    n.save()

            uid = user.objects.get(is_admin=1).user_id
            n = notification(notification_description="New Answer Post by user",user_id_id=uid,notification_date=d)
            n.save()
            
            return redirect('/clientfindit/clientanswers/%s'%id)
            
        else:   
            q = question.objects.all()
            u = user.objects.all()
            return render(request, 'cpostanswers.html',{'questions':q , 'users':u,'question_id':id, 'user_id':u_id})



def postquestions(request):
        u_id = request.session['cid']
        if request.method == 'POST':
            # print("------------doc------------",request.POST['answer_doc'])
            if 'question_doc' in request.FILES:
                doc = request.FILES['question_doc']
                handle_uploaded_file(request.FILES['question_doc'])
                print("------------doc------------",doc)
            else:
                doc = None
            current_date = datetime.now().date()
            f=question(
                keyword_id_id=request.POST['keyword_id'],
                user_id_id=u_id,
                description=request.POST['description'],
                question_date=current_date,
                question_doc=doc
                )
            
            f.save()
            
            d = date.today()
            if request.session['subscription'] != None:
                 key = f.keyword_id_id
                 print("------------subscription------------",key)
                 e = expertuserpref.objects.filter(keyword_id=key)
                 for i in e:
                    n = notification(notification_description="New Question Ask by user",notification_date=d,expert_id_id =i.expert_id_id,question_id_id=f.question_id)
                    n.save()


            id = user.objects.get(is_admin=1).user_id
            n = notification(notification_description="New Question Ask by user",user_id_id=id,notification_date=d)
            n.save()
            
            return redirect('/clientfindit/clientquestions/')
            
        else:   
            q = question.objects.all()
            u = user.objects.all()
            k = questionkeyword.objects.all()
            return render(request, 'cpostquestions.html',{'questions':q , 'users':u, 'user_id':u_id,'keyword':k})


def posvote(request):
        if request.method == 'POST':
            print("---- positive posvote ----")
            q_id = request.POST['question_id']
            u_id = request.session['cid']
            a_id = request.POST['answer_id']
            
            v = answervote.objects.get(answer_id=a_id)
            existing_vote = voted.objects.filter(user_id_id=u_id, answer_id_id=a_id).first()

            if existing_vote:
                if existing_vote.vote_type == -1:
                    v.negative_vote -=1
                    v.positive_vote +=1
                    existing_vote.vote_type = 1
                    existing_vote.save()
            else:
                v.positive_vote += 1
                obj = voted(user_id_id=u_id,answer_id_id=a_id,vote_type=1)
                obj.save()
                
            v.save()
                
            
            return redirect('/clientfindit/clientanswers/%s'%q_id)

            
        
def negvote(request):
        if request.method == 'POST':
            q_id = request.POST['question_id']
            u_id = request.session['cid']
            a_id = request.POST['answer_id']
            print("----------------negetive vote------------------")
            v = answervote.objects.get(answer_id=a_id)
            
            existing_vote = voted.objects.filter(user_id_id=u_id, answer_id_id=a_id).first()

            print("-----------------existing vote------------------",existing_vote.vote_type)
            if existing_vote:
                print("-----------------existing vote------------------")
                if existing_vote.vote_type == 1:
                    print("-----------------existing vote +1------------------")
                    v.positive_vote -=1
                    v.negative_vote +=1
                    
                    existing_vote.vote_type = -1
                    existing_vote.save()
            else:
                v.negative_vote += 1
                obj = voted(user_id_id=u_id,answer_id_id=a_id,vote_type=-1)
                obj.save()
                
            v.save()
            print("-----------------voted------------------")
            
            return redirect('/clientfindit/clientanswers/%s'%q_id)

@csrf_exempt

def subscription(request): 
        e = usersubscription.objects.all()
        # s_id = request.session['subscription']
        return render(request, 'csubscription.html',{'subs':e})   
        
    
def book(request):
        e = books.objects.all()
        page = request.GET.get('page', 1)
        paginator = Paginator(e, 4)
        try:
            p=paginator.page(page)
        except PageNotAnInteger:
            p=paginator.page(1)
        except EmptyPage:
            p = paginator.page(paginator.num_pages)
        return render(request,"cbooks.html",{'books':p})
    


def wishlists(request):
        if request.method == 'POST':
        
            try:
                print("----------try------------")
                u_id = request.session['cid']
                b_id = request.POST['book_id']
                print('-----------',u_id,b_id)
                f=wishlist(user_id_id=u_id,books_id_id=b_id)
                print("----------before save------------")
                f.save()
                print("----------after save------------")
                return redirect('/clientfindit/clientwishlists/')
            except:
                return redirect('/clientfindit/clientbooks/')
        e = wishlist.objects.all() 
        page = request.GET.get('page', 1)
        paginator = Paginator(e, 2)
        try:
            p=paginator.page(page)
        except PageNotAnInteger:
            p=paginator.page(1)
        except EmptyPage:
            p = paginator.page(paginator.num_pages)
            
        else:
            a = wishlist.objects.filter(user_id=request.session['cid'])
            return render(request, 'cwishlist.html',{'wishlist':p})
    
 
def video(request):
        e = videos.objects.all()
        
        page = request.GET.get('page', 1)
        paginator = Paginator(e, 4)
        try:
            p=paginator.page(page)
        except PageNotAnInteger:
            p=paginator.page(1)
        except EmptyPage:
            p = paginator.page(paginator.num_pages)
            
        return render(request,"cvideos.html",{'videos':p})
 
def deletebooks(request,id):
    b = wishlist.objects.get(wishlist_id=id)
    b.delete()
    return redirect('/clientfindit/clientwishlists/')

@csrf_exempt
def success(request,id):
    
    # if request.method == "POST":
            print("------------POST------------")
            uid = request.POST.get('user_id')
            print("--------------------------------",uid)
            e = user.objects.filter(user_id=uid).update(subscription_id=id)
            
            
            
            u = user.objects.get(user_id=uid)
            print("--------------------------------",uid,u)
            return render(request,"csuccess.html",{'data':u})
    # else:
    #     return redirect('/clientfindit/clientdashboard/')


def myques(request):
        k = questionkeyword.objects.all()
        e = question.objects.filter(user_id=request.session['cid'])
        page = request.GET.get('page', 1)
        paginator = Paginator(e, 2)
        try:
            p=paginator.page(page)
        except PageNotAnInteger:
            p=paginator.page(1)
        except EmptyPage:
            p = paginator.page(paginator.num_pages)
        return render(request, 'cquestions.html',{'questions':p,'keyword':k})


def myans(request):
    e = answer.objects.filter(user_id=request.session['cid'])
    page = request.GET.get('page', 1)
    paginator = Paginator(e, 2)
    try:
        p=paginator.page(page)
    except PageNotAnInteger:
        p=paginator.page(1)
    except EmptyPage:
        p = paginator.page(paginator.num_pages)
    return render(request, 'canswers.html',{'answers':p})


def logout(request):
    
        try:
            del request.session['cid']
            del request.session['cname']
            del request.session['subscription']
            del request.session['cemail']
        except:
            pass
        return redirect('/clientfindit/clientlogin/')
    

def favouriteans(request):
    u_id = request.session['cid']
    e = favouriteanswers.objects.filter(user_id_id=u_id)
    return render(request, 'cfavouriteans.html', {'favans': e})

def addfav(request, id):
    u_id = request.session['cid']
    if favouriteanswers.objects.filter(user_id_id=u_id, answer_id_id=id).exists():
        messages.warning(request, "This answer is already in your favorites.")
        return redirect('/clientfindit/clientfavans/')
    else:
        f = favouriteanswers(user_id_id=u_id, answer_id_id=id)
        f.save()
        messages.success(request, "Answer added to your favorites.")
        return redirect('/clientfindit/clientfavans/')

def delfav(request, id):
    f = favouriteanswers.objects.get(favouriteanswers_id=id)
    f.delete()
    return redirect('/clientfindit/clientfavans/')



def expert_profile(request,id):
    a = expertuserpref.objects.filter(expert_id=id)
    # print("-------------",a)
    e=answer.objects.all().order_by('-answer_date')[:6]
    w = answer.objects.filter(expert_id=id)
    # print("-------------",w)
    e = expertuser.objects.get(expert_id=id)
    # print("-------------",e)
    return render(request, 'cexprofile.html',{'experts':e,'keyword':a,'answers':w})


# def client_profile(request):
#     # if request.method == 'POST':
#         e = request.session['cid']  
#         a = user.objects.get(user_id=e)
#         # print("-------------",a)
#         # print("-------------",request.FILES['user_img'])
#         i= request.FILES['user_img']
#         handle_profile_image(i)
#         user.objects.filter(uaer_id=e).update(user_img=i)
#         print("-------------",a)


#         return render(request, 'cprofile.html',{'user':a})
def client_profile(request):
    e = request.session['cid']  
    a = user.objects.get(user_id=e)

    if request.method == 'POST':
        # Check if 'user_img' exists in request.FILES
        if 'user_img' in request.FILES:
            i = request.FILES['user_img']
            handle_profile_image(i)
            user.objects.filter(user_id=e).update(user_img=i)  # Fixed typo: 'uaer_id' -> 'user_id'
            print("Profile image updated:", i)
        else:
            print("No image uploaded.")

    return render(request, 'cprofile.html', {'user': a})

def changepass(request):
    a=request.session['cid']
    e = request.session['cemail']

    if request.method == 'POST':
        p = request.POST['pass']
        cp = request.POST['cpass']
        if p == cp:
            obj = user.objects.filter(user_id=a).update(password=p)
            return redirect('/clientfindit/clientprofile/')
        else:
            messages.error(request,"Password and Confirm Password not match...")
            return render(request, 'changepass.html')
    else:
         return render(request, 'changepass.html')

# def delexpertimg(request,id):
    
#     a = expertuser.objects.filter(expert_id=id)
#     a.delete()
#     return redirect('/clientexpertpro/')

def contact(request):
    return render(request, 'ccontact.html')

def feedbacks(request):
    if request.method == 'POST':
        u_id = request.session['cid']
        w=feedback(
            user_id_id=u_id,
            description=request.POST['description'],
            feedback_date=datetime.now().date()
        )
        w.save()
        return redirect('/clientfindit/clientfeedback/')
    else:
        u=user.objects.get(user_id=request.session['cid'])
        f=feedback.objects.all()
        return render(request, 'cfeedback.html',{'feedback':f,'users':u})
    
