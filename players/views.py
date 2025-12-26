from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q, Avg
from .models import Player, Team, Season, PlayerStatistics, TeamStanding


class PlayerListView(ListView):
    """Liste tous les joueurs avec filtrage par équipe/position"""
    model = Player
    paginate_by = 25
    template_name = 'players/player_list.html'
    context_object_name = 'players'

    def get_queryset(self):
        queryset = Player.objects.filter(is_active=True).select_related('team')
        
        team_id = self.request.GET.get('team')
        if team_id:
            queryset = queryset.filter(team_id=team_id)
        
        position = self.request.GET.get('position')
        if position:
            queryset = queryset.filter(position=position)
        
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(common_name__icontains=search) |
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)
            )
        
        sort_by = self.request.GET.get('sort', '-overall')
        queryset = queryset.order_by(sort_by)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teams'] = Team.objects.all()
        context['positions'] = Player.POSITION_CHOICES
        return context


class PlayerDetailView(DetailView):
    """Affiche les détails d'un joueur (style PES Master)"""
    model = Player
    template_name = 'players/player_detail.html'
    slug_field = 'common_name'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return Player.objects.select_related('team').prefetch_related('statistics')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        player = self.object
        context['current_stats'] = player.statistics.filter(
            season__is_current=True
        ).first()
        context['season_stats'] = player.statistics.all()
        return context


class TeamListView(ListView):
    """Liste toutes les équipes ISCAE"""
    model = Team
    template_name = 'players/team_list.html'
    context_object_name = 'teams'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        for team in context['teams']:
            team.squad_count = team.players.filter(is_active=True).count()
            stats = team.players.filter(is_active=True).aggregate(
                avg_rating=Avg('overall')
            )
            team.avg_rating = round(stats['avg_rating'], 1) if stats['avg_rating'] else 0
        return context


class TeamStandingsView(ListView):
    """Affiche le classement des équipes pour une saison"""
    model = TeamStanding
    template_name = 'players/team_standings.html'
    context_object_name = 'standings'

    def get_queryset(self):
        season_id = self.kwargs.get('season_id')
        if season_id:
            return TeamStanding.objects.filter(season_id=season_id).order_by('-points', '-goals_for')
        # Affiche la saison courante par défaut
        current_season = Season.objects.filter(is_current=True).first()
        if current_season:
            return TeamStanding.objects.filter(season=current_season).order_by('-points', '-goals_for')
        return TeamStanding.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        season_id = self.kwargs.get('season_id')
        if season_id:
            context['current_season'] = Season.objects.get(id=season_id)
        else:
            context['current_season'] = Season.objects.filter(is_current=True).first()
        context['seasons'] = Season.objects.all()
        return context


class TopScorersView(ListView):
    """Affiche les classements des buteurs, passes décisives, etc."""
    model = PlayerStatistics
    template_name = 'players/top_players.html'
    context_object_name = 'statistics'

    def get_queryset(self):
        season_id = self.kwargs.get('season_id')
        if season_id:
            return PlayerStatistics.objects.filter(season_id=season_id).select_related('player')
        # Saison courante par défaut
        current_season = Season.objects.filter(is_current=True).first()
        if current_season:
            return PlayerStatistics.objects.filter(season=current_season).select_related('player')
        return PlayerStatistics.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        season_id = self.kwargs.get('season_id')

        if season_id:
            season = Season.objects.get(id=season_id)
            stats = PlayerStatistics.objects.filter(season_id=season_id).select_related('player')
        else:
            season = Season.objects.filter(is_current=True).first()
            if season:
                stats = PlayerStatistics.objects.filter(season=season).select_related('player')
            else:
                stats = PlayerStatistics.objects.none()

        # Classements
        context['current_season'] = season
        context['seasons'] = Season.objects.all()
        context['top_scorers'] = stats.order_by('-goals')[:10]
        context['top_assists'] = stats.order_by('-assists')[:10]
        context['top_defense'] = stats.order_by('-tackles', '-interceptions')[:10]
        context['yellow_cards'] = stats.order_by('-yellow_cards')[:10]
        context['red_cards'] = stats.order_by('-red_cards')[:10]

        return context
