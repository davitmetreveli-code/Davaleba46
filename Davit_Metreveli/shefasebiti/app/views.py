from django.shortcuts import render
from .models import Photo, Category


def upload_photo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        file = request.FILES.get('file')
        category_id = request.POST.get('category')

        category = Category.objects.get(id=category_id)

        Photo.objects.create(
            title=title,
            description=description,
            image=image,
            file=file,
            category=category
        )

    categories = Category.objects.all()
    photos = Photo.objects.all()

    return render(request, 'upload.html', {'categories': categories, 'photos': photos})