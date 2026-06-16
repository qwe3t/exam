from django.db import models

# Create your models here.


class Teacher(models.Model):
    DIRECTION_CHOISES = (
        ("be", "Back-End"),
        ("fe", "Front-End"),
        ("smm", "SMM")
    )
    first_name = models.CharField(verbose_name='Имя', max_length=250)
    direction = models.CharField(max_length=100, verbose_name="направление", 
                                 choices=DIRECTION_CHOISES)
    
    def __str__(self):
        return self.first_name
    

class Group(models.Model):
    name = models.CharField(max_length=100)
    mentor = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    def __str__(self):
        return self.name

class Student(models.Model):
    name = models.CharField(max_length=100)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    def __str__(self):
        return self.name


class StudentMark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    mark = models.IntegerField()
    def __str__(self):
        return str(self.mark)
