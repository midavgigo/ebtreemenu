from django.http import JsonResponse
from django.views import View
from django.shortcuts import render
from .services.entry_point import EntryPointService
from .models import EntryPoint

def build_tree(data, current_path=''):
    result = {}
    for key, value in data.items():
        node_path = f"{current_path}/{key}" if current_path else key
        result[key] = {
            'name': key,
            'children': build_tree(value, node_path),
            'path': node_path
        }
    return result

def tree_view(request):
    path = request.path
    if path[-1] == "/":
        path = path[:-1]
    tree = EntryPointService.build_tree(path)
    context = {
        'tree': build_tree(tree),
        'current_path': path
    }
    return render(request, 'index.html', context)