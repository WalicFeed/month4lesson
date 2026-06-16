from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from datetime import datetime
from . import models
from django.db.models import F
from django.views import generic

class HomeView(generic.View):
    def get(self, request):
        return HttpResponse("Hello world")
    

# def home_view(request):
#     if request.method == 'GET':
#         return HttpResponse("Hello world")

class FighterListView(generic.ListView):
    template_name = 'fighters/fighters_list.html'
    model = models.Fighter
    paginate_by = 2
    ordering = ['-id']
    def get_queryset(self):
        return self.model.objects.all().order_by('-id')
    def get_context_data(self, **kwargs):
        context = super().get_context_data( **kwargs)
        context['fighters'] = context['page_obj']
        context['facts'] = models.FactsMk.objects.all().order_by('-id')
        return context
    

# def fighters_list_view(request):
#     if request.method == 'GET':
#         fighters = models.Fighter.objects.all().order_by('-id')
#         paginator = Paginator(fighters, 2)
#         page = request.GET.get('page')
#         page_obj = paginator.get_page(page)
#         context = {
#             "fighters": page_obj,
#             "facts": models.FactsMk.objects.all().order_by('-id')
#         }
#         return render(request, template_name = 'fighters/fighters_list.html', context = context)

class FighterDetailView(generic.DetailView):
    template_name = 'fighters/fighters_detail.html'
    context_object_name = 'fighter_id'
    pk_url_kwarg = 'id'
    model = models.Fighter
    def get_object(self, queryset = None):
        obj = super().get_object(queryset)
        request = self.request
        views_blog = request.session.get('views_blog', [])
        if obj.pk not in views_blog:
            self.model.objects.filter(pk=obj.pk).update(views=F('views')+1)
            views_blog.append(obj.pk)
            request.session['views_blog'] = views_blog
            obj.refresh_from_db()
        return obj

# def fighter_detail_view(request, id):
#     if request.method == 'GET':
#         fighter_id = get_object_or_404(models.Fighter, id=id)
#         views_blog = request.session.get('views_blog', [])
#         if id not in views_blog:
#             fighter_id.views = F('views') + 1
#             fighter_id.save()
#             fighter_id.refresh_from_db()
#         views_blog.append(id)
#         request.session['views_blog'] = views_blog
#         context = {
#             "fighter_id": fighter_id
#         }
#         return render(request, template_name = 'fighters/fighters_detail.html', context = context)

class PersonMkView(generic.TemplateView):
    template_name = 'person_mk.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "title": "Scorpion",
            "name": "Hanzo Hasashi",
            "time": datetime.now(),
            "capabilities": [
                "Kunai",
                "kanata",
                "fire",
                "fatality fire"
            ]
        })
        return context
    
# def persons_mk_view(request):
#     if request.method == 'GET':
#         context = {
#             "title": "Scorpion",
#             "name": "Hanzo Hasashi",
#             "time": datetime.now(),
#             "capabilities": [
#                 "Kunai",
#                 "kanata",
#                 "fire",
#                 "fatality fire"
#             ]
#         }
#     return render(request, 'person_mk.html', context)

class SearchView(generic.ListView):
    template_name = 'fighters/fighters_list.html'
    context_object_name = 'fighters'
    model = models.Fighter

    def get_queryset(self):
        return self.model.objects.filter(title__icontains=self.request.GET.get('s'))
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['s'] = self.request.GET.get('s')
        return context

# def search_view(request):
#     query = request.GET.get('s', '').strip()
#     if query:
#         fighters = models.Fighter.objects.filter(title__icontains=query).order_by('-id')
#     else:
#         fighters = models.Fighter.objects.none()

#     context = {
#         'fighters': fighters,
#         'facts': models.FactsMk.objects.all().order_by('-id')
#     }
#     return render(request, 'fighters/fighters_list.html', context)
