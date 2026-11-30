from django.http import HttpResponseRedirect, HttpResponse
from django.shortcuts import render
from django import forms
from django.urls import reverse

from . import util
import random
import markdown2

def index(request):
    query = request.GET.get("q")
    entries = util.list_entries()

    if query:
        entry = util.get_entry(query)

        if entry:
            return HttpResponseRedirect(f"wiki/{query}")

        else:
            match = []
            for e in entries:
                if query.lower() in e.lower():
                    match.append(e)

            return render(request, "encyclopedia/index.html", {
                        "entries": match,
                        "query": query
                    })

    else:
        return render(request, "encyclopedia/index.html", {
            "entries": entries
        })

def title(request, title):
    entry = util.get_entry(title)
    if entry:
        markdown = markdown2.markdown(entry)

        return render(request, "encyclopedia/wiki-entry.html", {
            "entry": markdown,
            "title": title
        })
    else:
        return render(request, "encyclopedia/wiki-entry.html", {
                    "entry": None,
                    "title": title
                })

## -- Create new entry
class NewEntry(forms.Form):
    title = forms.CharField(label="Title")
    content = forms.CharField(widget=forms.Textarea, label="Content")

def addEntry(request):
    entries = util.list_entries()

    if request.method == "POST":
        form = NewEntry(
            request.POST
        )

        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]

            for e in entries:
                if title.lower() in e.lower():
                    return render(request, "encyclopedia/add.html", {
                        "form": form,
                        "error": f'Title "{title}" already exists.',
                        "title_error": True
                    })
                
            util.save_entry(title, content)

            # return HttpResponseRedirect(reverse(f"encyclopedia:title"))
            return HttpResponseRedirect(f"/wiki/{title}")
        else:
            return render(request, "encyclopedia:add.html", {
                "form": form
            })

    return render(
        request, "encyclopedia/add.html", {
            "form": NewEntry()
        }
    )

class EditEntry(forms.Form):
    title = forms.CharField(label="Title")
    content = forms.CharField(widget=forms.Textarea, label="Content")

def editEntry(request, title):
    return render(request, "encyclopedia/edit-entry.html", {
        "entry": util.get_entry(title),
        "title": title,
        "form": EditEntry()
    })

def saveEditEntry(request):
    if request.method == "POST":
        form = EditEntry(
            request.POST
        )

        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]
                
            util.save_entry(title, content)

            # return HttpResponseRedirect(reverse(f"encyclopedia:title"))
            return HttpResponseRedirect(f"/wiki/{title}")
    else:
        return HttpResponse("cannot /GET request this endpoint.")

def getrandom(request):
    allEntries = util.list_entries()
    random_number = random.randint(1, len(allEntries) - 1)

    random_entry = allEntries[random_number]

    return render(request, "encyclopedia/wiki-entry.html", {
        "entry": markdown2.markdown(util.get_entry(random_entry)),
        "title": random_entry
    })

