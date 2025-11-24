from django.db import models

class EntryPoint(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    
    class Meta:
        managed = False 
        db_table = 'entrypoints'
    
    def __str__(self):
        return self.name

class Child(models.Model):
    parent = models.ForeignKey(
        EntryPoint, 
        on_delete=models.DO_NOTHING, 
        related_name='child_parents',
        db_column='parentid'
    )
    child = models.ForeignKey(
        EntryPoint, 
        on_delete=models.DO_NOTHING, 
        related_name='child_children', 
        db_column='childid'
    )
    
    class Meta:
        managed = False
        db_table = 'childs'
        unique_together = [['parent', 'child']]