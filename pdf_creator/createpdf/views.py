from django.shortcuts import render
from .forms import UploadFileForm
from .pdf_creator import generate_ebook
from .quotes import message
#Download File
from django.http import FileResponse, Http404
from django.conf import settings
import os

# Create your views here.

def index(request):
    return render(request, "createpdf/index.html")


def upload_file(request):
    quote = message()
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            title = form.cleaned_data['title']
            author = form.cleaned_data['author']
            files = request.FILES.getlist('files')
            files_count = len(files)
            pdf_path = generate_ebook(title, author, files)

            if not pdf_path or not os.path.exists(pdf_path):
                return render(request, "createpdf/index.html", {
                    "form":form, 
                    "error": "PDF generation failed. Upload textual files only! ",
                    "quote":quote
                })

            pdf_url = settings.MEDIA_URL + os.path.basename(pdf_path)
            return render(request, "createpdf/index.html", {
                "form":form, 
                "files_count":files_count,
                "pdf_url":pdf_url,
                "quote":quote
            })
    
    form = UploadFileForm()
    return render(request, "createpdf/index.html", {"form":form, "quote":quote})



def downloadfile(request):
    file_path = os.path.join(settings.BASE_DIR, "files", "eBook.pdf")

    if os.path.exists(file_path):
        return FileResponse(open(file_path, "rb"), as_attachment=True, filename="eBook.pdf")

    raise Http404("File not found")