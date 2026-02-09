from django.shortcuts import render, redirect

def student_list(request):
    students = ["Alice", "Bob", "Charlie"]
    welcome_message = "Welcome to the Students Page!"

    if request.method == "POST":
        # optional form redirect
        return redirect("students:list")

    return render(
        request,
        "students/student_list.html",
        {
            "students": students,
            "welcome_message": welcome_message
        }
    )
