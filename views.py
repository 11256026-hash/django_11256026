from django.shortcuts import render

def student_info(request):
    context = {
        'school': '台北商業大學',
        'department': '五專資管科',
        'student_id': '11256026',
        'name': '何彥葶',
    }
    return render(request, 'student/info.html', context)

