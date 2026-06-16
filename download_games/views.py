from django.shortcuts import get_object_or_404
from django.views import generic
from . import models, forms

class CreateGameView(generic.CreateView):
    template_name = 'create_game.html'
    model = models.Game
    form_class = forms.GameForm
    success_url = '/game_list/'

    def form_valid(self, form):
        print(form.changed_data)
        return super(CreateGameView, self).form_valid(form=form)

class GameListView(generic.ListView):
    template_name = 'game_list.html'
    model = models.Game
    context_object_name = 'game'

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')

class UpdateGameView(generic.UpdateView):
    template_name = 'update_game.html'
    model = models.Game
    success_url = '/game_list/'
    form_class = forms.GameForm

    def get_object(self, **kwargs):
        game_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id=game_id)

    def form_valid(self, form):
        print(form.cleaned_data)
        return super(UpdateGameView, self).form_valid(form=form)

class DeleteGameView(generic.DeleteView):
    template_name = 'confirm_delete.html'
    success_url = '/game_list/'
    context_object_name = 'game_id'
    model = models.Game

    def get_object(self, **kwargs):
        game_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id=game_id)
