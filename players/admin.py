from django.contrib import admin
from .models import Team, Player, Season, PlayerStatistics, TeamStanding


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'founded_year', 'created_at')
    search_fields = ('name', 'city')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('common_name', 'team', 'position', 'shirt_number', 'overall', 'is_active')
    list_filter = ('team', 'position', 'is_active', 'created_at')
    search_fields = ('common_name', 'first_name', 'last_name', 'nationality')
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'common_name', 'date_of_birth', 'nationality', 'birth_place')
        }),
        ('Données de jeu', {
            'fields': ('team', 'position', 'shirt_number', 'preferred_foot', 'work_rate_attack', 'work_rate_defense')
        }),
        ('Physique', {
            'fields': ('height_cm', 'weight_kg')
        }),
        ('Attributs (PES Style)', {
            'fields': ('overall', 'attacking', 'dribbling', 'defending', 'passing', 'physicality', 'goalkeeping')
        }),
        ('Média', {
            'fields': ('image_url',)
        }),
        ('Statut', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ('season_year', 'start_date', 'end_date', 'is_current')
    list_filter = ('is_current', 'season_year')

@admin.register(PlayerStatistics)
class PlayerStatisticsAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'appearances', 'goals', 'assists')
    list_filter = ('season', 'player__team')
    search_fields = ('player__common_name',)

@admin.register(TeamStanding)
class TeamStandingAdmin(admin.ModelAdmin):
    list_display = ('team', 'season', 'matches_played', 'points', 'goals_for', 'goals_against', 'yellow_cards', 'red_cards')
    list_filter = ('season', 'team')
    search_fields = ('team__name',)
    fieldsets = (
        ('Équipe et Saison', {
            'fields': ('team', 'season')
        }),
        ('Matchs', {
            'fields': ('matches_played', 'wins', 'draws', 'losses')
        }),
        ('Buts', {
            'fields': ('goals_for', 'goals_against', 'points')
        }),
        ('Cartons', {
            'fields': ('yellow_cards', 'red_cards')
        }),
    )
