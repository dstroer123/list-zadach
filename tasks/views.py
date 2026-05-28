from django.http import HttpResponse


def home(request):
    return HttpResponse("Главная страница")


def task_list(request):
    return HttpResponse("Список задач")


def task_detail(request, pk):
    return HttpResponse(f"Детали задачи {pk}")


def task_create(request):
    return HttpResponse("Создать задачу")


def task_edit(request, pk):
    return HttpResponse(f"Редактировать задачу {pk}")


def task_delete(request, pk):
    return HttpResponse(f"Удалить задачу {pk}")


def task_complete(request, pk):
    return HttpResponse(f"Задача {pk} выполнена")


def completed_tasks(request):
    return HttpResponse("Выполненные задачи")


def pending_tasks(request):
    return HttpResponse("Невыполненные задачи")


def task_search(request):
    return HttpResponse("Поиск задач")