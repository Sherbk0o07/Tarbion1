from django.contrib import admin
from .models import (
    BoshMaydonlar, Insta_img, Ijtimoiy_tarmoq, NewsCategory,
    NewsTag, TeacherImg, M_Sharoit, TeacherS, SchoolNews,
    NewsMotivation, NewsImg, FeedbackImg, Feedback, ImgF,
    Teacher, GradeImg, Class, Gallery, Fanlar, DarsVaqtlari,
    DarsImg, Experience_Des, Experience, MainHeader, Student
)
# Register your models here.


@admin.register(BoshMaydonlar)
class BoshMaydonlarAdmin(admin.ModelAdmin):
    ...


@admin.register(Insta_img)
class Insta_img(admin.ModelAdmin):
    ...

@admin.register(Ijtimoiy_tarmoq)
class Ijtimoiy_tarmoq(admin.ModelAdmin):
    ...


@admin.register(NewsCategory)
class NewsCategory(admin.ModelAdmin):
    ...


@admin.register(NewsTag)
class NewsTag(admin.ModelAdmin):
    ...

@admin.register(TeacherImg)
class TeacherImg(admin.ModelAdmin):
    ...

@admin.register(M_Sharoit)
class MSharoit(admin.ModelAdmin):
    ...
@admin.register(TeacherS)
class TeacherS(admin.ModelAdmin):
    ...
@admin.register(SchoolNews)
class News(admin.ModelAdmin):
    ...


@admin.register(NewsMotivation)
class NewsMativation(admin.ModelAdmin):
    ...


@admin.register(NewsImg)
class NewsImg(admin.ModelAdmin):
    ...


@admin.register(FeedbackImg)
class FeedbackImg(admin.ModelAdmin):
    ...


@admin.register(Feedback)
class Feedback(admin.ModelAdmin):
    ...


@admin.register(ImgF)
class ImgF(admin.ModelAdmin):
    ...

@admin.register(Teacher)
class Teacher(admin.ModelAdmin):
    ...

@admin.register(GradeImg)
class GradeImg(admin.ModelAdmin):
    ...

@admin.register(Class)
class Class(admin.ModelAdmin):
    ...

@admin.register(Gallery)
class Gallery(admin.ModelAdmin):
    ...

@admin.register(Fanlar)
class Fanlar1(admin.ModelAdmin):
    ...

@admin.register(DarsVaqtlari)
class DarsVaqtlari(admin.ModelAdmin):
    ...


@admin.register(DarsImg)
class DarsImg(admin.ModelAdmin):
    ...

@admin.register(Experience_Des)
class Experience_DesAdmin(admin.ModelAdmin):
    ...

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    ...

@admin.register(MainHeader)
class MainHeaderAdmin(admin.ModelAdmin):
    ...

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    ...