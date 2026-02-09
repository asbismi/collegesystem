from django.shortcuts import render, redirect

def teacher_list(request):
    teachers = ["Dr. Smith", "Prof. Johnson", "Ms. Lee"]
    welcome_message = "Welcome to the Teachers Page!"

    if request.method == "POST":
        return redirect("teachers:list")

    return render(
        request,
        "teachers/teacher_list.html",
        {
            "teachers": teachers,
            "welcome_message": welcome_message
        }
    )
