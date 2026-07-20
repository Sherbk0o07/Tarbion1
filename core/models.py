from django.db import models
from django.contrib.auth.models import User


# Create your models here.


class BoshMaydonlar(models.Model):
    logo = models.ImageField(upload_to="img/logo")
    dars_vaqti = models.CharField(max_length=100)
    telefon_raqam = models.CharField(max_length=100)
    telefon_raqam2 = models.CharField(max_length=100)
    email = models.EmailField(null=True,blank=True)
    pastki_menu_tasnif = models.TextField()
    address = models.CharField(max_length=100)

    rasm_pastki_chap = models.ImageField(upload_to="img/logo")
    rasm_pastki_ong = models.ImageField(upload_to="img/logo")

    copyright = models.CharField(max_length=100)

    # class Meta:

    def __str__(self):
        return self.telefon_raqam


class Insta_img(models.Model):
    url = models.URLField()
    img = models.ImageField(upload_to="img/logo")




class Ijtimoiy_tarmoq(models.Model):
    img = models.ImageField("ijtimoiy_tarmoq/")
    url = models.URLField(unique=True)


class NewsCategory(models.Model):
    name = models.CharField(max_length=200)

    parents = models.ManyToManyField(
        'self',
        blank=True,
        symmetrical=False,
        related_name='children',
    )

    def __str__(self):
        return self.name


class NewsTag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class NewsMotivation(models.Model):
    mativation = models.TextField()


    def __str__(self):
        return self.mativation


class NewsImg(models.Model):
    img = models.ImageField(upload_to="img/news")


class SchoolNews(models.Model):
    category = models.ForeignKey(NewsCategory, on_delete=models.SET_NULL, null=True, related_name='category_name')
    tag = models.ManyToManyField(NewsTag)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField()
    img = models.ImageField(upload_to="img/news")
    title = models.CharField(max_length=200)
    description = models.TextField()

    img1 = models.ImageField(upload_to="img/news", null=True, blank=True)
    img2 = models.ImageField(upload_to="img/news", null=True, blank=True)
    title1 = models.CharField(max_length=200, null=True, blank=True)
    description1 = models.TextField(null=True, blank=True)

    is_recent = models.BooleanField(default=True)


    def __str__(self):
        return self.title

class FeedbackImg(models.Model):
    img = models.ImageField(upload_to="img/feedback")


class Feedback(models.Model):
    author = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    img = models.ImageField(upload_to="img/feedback")
    description = models.TextField()
    reyting = models.IntegerField()


    def __str__(self):
        return self.author


class ImgF(models.Model):
    img = models.ImageField(upload_to="img/")

class TeacherImg(models.Model):
    img = models.ImageField(upload_to="img/teacher")



class Teacher(models.Model):
    order_by = models.PositiveIntegerField(default=0)
    firstname = models.CharField(max_length=100)
    dars_kunlari = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=14)
    email = models.EmailField(null=True,blank=True)
    daraja = models.TextField()
    img = models.ImageField(upload_to="img/teacher")
    img_2 = models.ImageField(upload_to='img/teacher')
    tag = models.ManyToManyField(NewsTag)
    information = models.TextField()
    profisional_skills = models.TextField()




    def __str__(self):
        return self.firstname

class TeacherS(models.Model):
    teachers = models.ForeignKey(Teacher,on_delete=models.CASCADE)
    name = models.CharField()
    daraja = models.PositiveIntegerField()


    def __str__(self):
        return self.teachers.firstname


class GradeImg(models.Model):
    img1 = models.ImageField(upload_to="img/")
    img2 = models.ImageField(upload_to="img/")
    img3 = models.ImageField(upload_to="img/")


class Class(models.Model):
    sinf_raqam = models.IntegerField()
    sinf = models.CharField(max_length=100)


    def __str__(self):
        return self.sinf


class Gallery(models.Model):
    img1 = models.ImageField(upload_to='img/')
    img2 = models.ImageField(upload_to='img/')
    img3 = models.ImageField(upload_to='img/')
    img4 = models.ImageField(upload_to='img/')

    description = models.TextField()
    name = models.CharField(max_length=100)


    def __str__(self):
        return self.name

class DarsImg(models.Model):
    img = models.ImageField(upload_to='img/')


class DarsVaqtlari(models.Model):
    name = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='img/logo')


    def __str__(self):
        return self.name


class Experience_Des(models.Model):
    name = models.CharField(max_length=200)
    is_active = models.BooleanField()


    def __str__(self):
        return self.name

class M_Sharoit(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Experience(models.Model):
    experience_year = models.CharField(max_length=100)
    img = models.ImageField(upload_to="img/")
    img4 = models.ImageField(upload_to="img/")
    img1 = models.ImageField(upload_to="img/")
    img3 = models.ImageField(upload_to="img/")
    experience = models.ManyToManyField(Experience_Des)
    title = models.CharField(max_length=200)
    description = models.TextField()


    def __str__(self):
        return self.title

class Fanlar(models.Model):
    name = models.CharField(max_length=200)
    img = models.ImageField(upload_to="img/")


class MainHeader(models.Model):
    name = models.CharField(max_length=200)
    name2 = models.CharField(max_length=200)
    img = models.ImageField(upload_to="img/")
    img_background = models.ImageField(upload_to="img/")


class Student(models.Model):
    o_name = models.CharField(max_length=200)
    parents_name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=14)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Name:{self.o_name} Crated at:{self.created_at}"
