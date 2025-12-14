def handle_uploaded_file(f):
    with open('clientfindit/static/doc/'+f.name, 'wb+') as destination:
        for chunk in f.chunks():
            destination.write(chunk)

def handle_profile_image(f):
    with open('adminfindit/static/assets/images/'+f.name, 'wb+') as destination:
        for chunk in f.chunks():
            destination.write(chunk)
