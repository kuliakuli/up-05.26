from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import timedelta
import json
from .models import Tasks, Projects, Users, Comments


def index(request):
    selected_user_id = request.GET.get('user_id')
    selected_user = None

    if selected_user_id:
        try:
            selected_user = Users.objects.get(id=selected_user_id)
        except Users.DoesNotExist:
            selected_user = Users.objects.first()
    else:
        selected_user = Users.objects.first()

    tasks = Tasks.objects.filter(assigned_to=selected_user).order_by('-created_at')
    current_task = tasks.filter(status='in_progress').first()

    projects = Projects.objects.all()
    users = Users.objects.all()

    stats_data = []
    if selected_user:
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=6)

        current_date = start_date
        while current_date <= end_date:
            count = Tasks.objects.filter(
                assigned_to=selected_user,
                status='done',
                created_at__date=current_date
            ).count()
            stats_data.append(count)
            current_date += timedelta(days=1)
    else:
        stats_data = [0, 0, 0, 0, 0, 0, 0]

    stats_data_json = json.dumps(stats_data)

    context = {
        'task': current_task,
        'tasks': tasks,
        'projects': projects,
        'users': users,
        'selected_user': selected_user,
        'stats_data_json': stats_data_json,
    }
    return render(request, 'index.html', context)


def take_task(request, task_id):
    task = get_object_or_404(Tasks, id=task_id)

    Tasks.objects.filter(assigned_to=task.assigned_to, status='in_progress').update(status='new')

    task.status = 'in_progress'
    task.save()

    return redirect('index')


def add_comment(request, task_id):
    task = get_object_or_404(Tasks, id=task_id)
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            user_id = request.POST.get('user_id')
            if user_id:
                user = get_object_or_404(Users, id=user_id)
            else:
                user = Users.objects.first()

            Comments.objects.create(
                user=user,
                task=task,
                content=content
            )
    return redirect('index')


def create_task(request):
    if request.method == 'POST':
        title = request.POST.get('title', 'Новая задача')
        project_id = request.POST.get('project')
        assigned_to_id = request.POST.get('assigned_to')
        description = request.POST.get('description', '')
        priority = request.POST.get('priority', 'medium')

        Tasks.objects.create(
            title=title,
            project_id=project_id,
            assigned_to_id=assigned_to_id,
            description=description,
            priority=priority,
            status='new'
        )
    return redirect('index')


def complete_task(request, task_id):
    task = get_object_or_404(Tasks, id=task_id)
    task.status = 'done'
    task.save()
    return redirect('index')