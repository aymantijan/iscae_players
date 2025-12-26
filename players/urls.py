from django.urls import path
from . import views

app_name = 'players'

urlpatterns = [
    path('', views.PlayerListView.as_view(), name='player_list'),
    path('joueur/<str:slug>/', views.PlayerDetailView.as_view(), name='player_detail'),
    path('equipes/', views.TeamListView.as_view(), name='team_list'),
# Classements
    path('classement/', views.TeamStandingsView.as_view(), name='team_standings'),
    path('classement/<int:season_id>/', views.TeamStandingsView.as_view(), name='team_standings_season'),
    path('top-joueurs/', views.TopScorersView.as_view(), name='top_players'),
    path('top-joueurs/<int:season_id>/', views.TopScorersView.as_view(), name='top_players_season'),
]