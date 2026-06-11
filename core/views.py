from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .ai_utils import ask_pdf, extract_skills
from .forms import DocumentForm,ProfileForm
from .models import Document, ChatHistory,Profile
from .pdf_utils import extract_text_from_pdf
from .ai_utils import ask_pdf
from django.contrib.auth import logout
from django.shortcuts import redirect

def home(request):
    return render(request, 'home.html')


def logout_user(request):
    logout(request)
    return redirect('/login/')

def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


@login_required
def dashboard(request):

    documents = Document.objects.filter(
        user=request.user
    )

    total_documents = documents.count()

    total_chats = ChatHistory.objects.filter(
        document__user=request.user
    ).count()

    total_characters = sum(
        len(doc.content or "")
        for doc in documents
    )

    context = {
        "documents": documents,
        "total_documents": total_documents,
        "total_chats": total_chats,
        "total_characters": total_characters,
    }

    return render(
        request,
        "dashboard.html",
        context
    )

@login_required
def upload_document(request):

    if request.method == 'POST':

        form = DocumentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            document = form.save(
                commit=False
            )

            document.user = request.user

            document.save()

            pdf_path = document.file.path

            with open(pdf_path, "rb") as pdf_file:

                document.content = extract_text_from_pdf(
                    pdf_file
                )
            try:

                 document.skills = extract_skills(
                  document.content
                  )

            except Exception:

                 document.skills = (
                "AI service unavailable"
                    )


            document.save()

            return redirect('dashboard')

    else:

        form = DocumentForm()

    return render(
        request,
        'upload.html',
        {
            'form': form
        }
    )


@login_required
def ask_document(request, doc_id):

    document = get_object_or_404(
        Document,
        id=doc_id,
        user=request.user
    )

    answer = None

    if request.method == "POST":

        question = request.POST.get("question")

        answer = ask_pdf(
            document.content,
            question
        )

        ChatHistory.objects.create(
            document=document,
            question=question,
            answer=answer
        )

    history = ChatHistory.objects.filter(
        document=document
    ).order_by('-created_at')

    return render(
        request,
        "ask_document.html",
        {
            "document": document,
            "answer": answer,
            "history": history
        }
    )

@login_required
def generate_summary(request, doc_id):

    document = get_object_or_404(
        Document,
        id=doc_id,
        user=request.user
    )

    summary = ask_pdf(
        document.content,
        "Generate a professional executive summary of this document."
    )

    return render(
        request,
        "summary.html",
        {
            "document": document,
            "summary": summary
        }
    )
@login_required
def ask_all_documents(request):

    answer = None

    if request.method == "POST":

        question = request.POST.get("question")

        documents = Document.objects.filter(
            user=request.user
        )

        combined_content = ""

        for doc in documents:
            combined_content += doc.content + "\n\n"

        answer = ask_pdf(
            combined_content,
            question
        )

    return render(
        request,
        "ask_all.html",
        {
            "answer": answer
        }
    )


@login_required
def profile(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

    else:

        form = ProfileForm(
            instance=profile
        )

    return render(
        request,
        'profile.html',
        {
            'form': form,
            'profile': profile
        }
    )