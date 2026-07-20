from django.shortcuts import render
from django.views.generic import TemplateView, DetailView, CreateView
from .models import *

# Create your views here.


class BlogView(TemplateView):
    template_name = 'blog.html'

    def get_context_data(self,*args,**kwargs):
        context = super().get_context_data(**kwargs)

        context['main'] = BoshMaydonlar.objects.first()
        context['insta_img'] = Insta_img.objects.all()
        context['social'] = Ijtimoiy_tarmoq.objects.all()
        context['news'] = SchoolNews.objects.order_by('?')
        context['feedback'] = Feedback.objects.all()
        context['teacher'] = Teacher.objects.all().order_by('-order_by')
        context['feedback_img'] = FeedbackImg.objects.first()
        context['img_f'] = ImgF.objects.first()
        context['grade_img'] = GradeImg.objects.first()
        context['class'] = Class.objects.all()
        context['dars'] = DarsVaqtlari.objects.all()
        context['gallery'] = Gallery.objects.first()
        context['dars_img'] = DarsImg.objects.first()
        context['experience_i'] = Experience_Des.objects.all()
        context['fanlar'] = Fanlar.objects.all()
        context['experience'] = Experience.objects.first()
        context['m_sh'] = M_Sharoit.objects.all ()
        context['news_r'] = SchoolNews.objects.order_by("?").all()[:4]
        context['tag'] = NewsTag.objects.order_by('?')[:4]

        return context


class HomeView(TemplateView):
    template_name = 'index.html'



    def get_context_data(self,*args,**kwargs):
        context = super().get_context_data(**kwargs)

        context['main'] = BoshMaydonlar.objects.first()
        context['insta_img'] = Insta_img.objects.all()
        context['social'] = Ijtimoiy_tarmoq.objects.all()
        context['news'] = SchoolNews.objects.all()
        context['feedback'] = Feedback.objects.all()
        context['teacher'] = Teacher.objects.all().order_by('-order_by')
        context['feedback_img'] = FeedbackImg.objects.first()
        context['img_f'] = ImgF.objects.first()
        context['grade_img'] = GradeImg.objects.first()
        context['class'] = Class.objects.all()
        context['dars'] = DarsVaqtlari.objects.all()
        context['gallery'] = Gallery.objects.first()
        context['dars_img'] = DarsImg.objects.first()
        context['experience_i'] = Experience_Des.objects.all()
        context['experience'] = Experience.objects.first()
        context['m_sh'] = M_Sharoit.objects.all ()
        context['main_header']= MainHeader.objects.all()


        return context

import random

class NewsDetailView(DetailView):
    model = SchoolNews
    template_name = 'blog-details.html'
    context_object_name = 'news'

    def get_context_data(self,*args,**kwargs):
        context = super().get_context_data(**kwargs)

        context['mativation'] = NewsMotivation.objects.order_by('?').first()
        context['main'] = BoshMaydonlar.objects.first()
        context['insta_img'] = Insta_img.objects.all()
        context['category'] = NewsCategory.objects.all()
        context['news_r'] = SchoolNews.objects.all()[:4]
        context['tag'] = NewsTag.objects.all()
        context['social'] = Ijtimoiy_tarmoq.objects.all()
        context['news_img'] = NewsImg.objects.first()

        # filter(id=random.randint(0,NewsMotivation.objects.count()))
        return context

class TeacherDetailView(DetailView):
    model = Teacher
    template_name = 'team-details.html'
    context_object_name = 'teacher'


    def get_context_data(self,*args,**kwargs):
        context = super().get_context_data(**kwargs)

        context['main'] = BoshMaydonlar.objects.first()
        context['insta_img'] = Insta_img.objects.all()
        context['social'] = Ijtimoiy_tarmoq.objects.all()
        context['news'] = SchoolNews.objects.all()
        context['feedback'] = Feedback.objects.all()
        context['img_f'] = ImgF.objects.first()
        context['feedback_img'] = FeedbackImg.objects.first()
        context['teacher_img'] = TeacherImg.objects.first()
        context['grade_img'] = GradeImg.objects.first()
        context['class'] = Class.objects.all()
        context['teacher_skills']=TeacherS.objects.filter(teachers=self.get_object())
        context['dars'] = DarsVaqtlari.objects.all()
        context['gallery'] = Gallery.objects.first()
        context['dars_img'] = DarsImg.objects.first()

        return context



class ContactView(CreateView):
    model = Student
    fields = ['o_name', 'parents_name', 'phone_number', 'message']
    success_url = '/'
    template_name = 'contact.html'
    def get_context_data(self,*args,**kwargs):
        context = super().get_context_data(**kwargs)

        context['main'] = BoshMaydonlar.objects.first()
        context['insta_img'] = Insta_img.objects.all()
        context['social'] = Ijtimoiy_tarmoq.objects.all()
        context['news'] = SchoolNews.objects.all()
        context['feedback'] = Feedback.objects.all()
        context['img_f'] = ImgF.objects.first()
        context['feedback_img'] = FeedbackImg.objects.first()
        context['teacher_img'] = TeacherImg.objects.first()
        context['grade_img'] = GradeImg.objects.first()
        context['class'] = Class.objects.all()
        context['dars'] = DarsVaqtlari.objects.all()
        context['gallery'] = Gallery.objects.first()
        context['dars_img'] = DarsImg.objects.first()

        return context