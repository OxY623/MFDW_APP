from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from .models import Page
from .forms import ContactForm
from django.core.mail import send_mail, get_connection


# from django.http import HttpResponse


def index(request, pagename):
    pagename = f"/{pagename}"
    pg = get_object_or_404(Page, permalink=pagename)
    # pg = Page.objects.get(permalink=pagename)
    context = {"title": "", "content": "", "last_updated": ""}
    if pg:
        context = {
            "title": pg.title,
            "content": pg.bodytext,
            "last_updated": pg.update,
            "page_list": Page.objects.all(),
            "cur_permalink": pagename,
        }
    # return HttpResponse(
    #     """
    # <div style='color:red'>
    #     <h1>The Frontend89 Homepage</h1>
    #     <h2>Frontend89</h2>
    #     <hr>
    #     <button type="button" onclick="count()">Click Me!</button>
    #     <hr>
    #     <p id="counter">0</p>
    # </div>

    # <script>
    #     let x = 0;

    #     function count() {
    #         x += 1;
    #         document.getElementById("counter").innerText = x;
    #     }
    # </script>
    # """
    # assert False
    return render(request, "pages/page.html", context)
    # return render(request, "base.html")
    # )


def contact(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            # assert False
            con = get_connection("django.core.mail.backends.console.EmailBackend")
            send_mail(
                cd["subject"],
                cd["message"],
                cd.get("email", "noreply@example.com"),
                ["siteowner@example.com"],
                connection=con,
            )
            return HttpResponseRedirect("/contact/?submitted=True")
    else:
        form = ContactForm()
        if "submitted" in request.GET:
            submitted = True

    context = {"form": form, "page_list": Page.objects.all(), "submitted": submitted}
    return render(request, "pages/contact.html", context)
