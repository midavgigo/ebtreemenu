from django.db import connection
from typing import List, Dict, Optional
from ..models import EntryPoint

class EntryPointService:
    
    @staticmethod
    def add_entry_point(path: str) -> None:
        """
        Добавляет точку входа по пути
        Пример: EntryPointService.add_entry_point('/home/user/docs')
        """
        with connection.cursor() as cursor:
            cursor.callproc('addentrypoint', [path])
    
    @staticmethod
    def get_childs(path: str) -> List[Dict]:
        """
        Получает дочерние элементы по пути
        Пример: EntryPointService.get_childs('/home')
        """
        with connection.cursor() as cursor:
            cursor.callproc('getchilds', [path])
            columns = [col[0] for col in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    @staticmethod
    def get_childs_as_objects(path: str) -> List[EntryPoint]:
        """
        Возвращает дочерние элементы как объекты модели EntryPoint
        """
        childs_data = EntryPointService.get_childs(path)
        child_ids = [item['id'] for item in childs_data]
        return EntryPoint.objects.filter(id__in=child_ids)
    
    @staticmethod
    def build_tree(path: str = '') -> List:
        result = {}
        points = path.split("/")
        for i in range(len(points)-1, -1, -1):
            key = points[i]
            result = {key: result}
            for ep in EntryPointService.get_childs_as_objects('/'.join(points[:i+1])):
                if ep.name not in result[key].keys():
                    result[key][ep.name] = {}
        return result