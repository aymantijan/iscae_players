#!/usr/bin/env python
"""
Script utilitaire pour gérer les joueurs via la ligne de commande
"""

import os
import django
from django.core.management import execute_from_command_line

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'iscae_players.settings')
django.setup()

from players.models import Team, Player, Season
from datetime import datetime, date

def add_sample_data():
    """Ajoute des données d'exemple"""
    
    teams_data = [
        {'name': 'FC ISCAE United', 'slug': 'fc-iscae-united', 'city': 'Casablanca'},
        {'name': 'ISCAE Stars', 'slug': 'iscae-stars', 'city': 'Casablanca'},
        {'name': 'ISCAE Legacy', 'slug': 'iscae-legacy', 'city': 'Casablanca'},
    ]
    
    teams = {}
    for team_data in teams_data:
        team, created = Team.objects.get_or_create(**team_data)
        teams[team_data['name']] = team
        if created:
            print(f"✓ Équipe créée: {team.name}")
    
    season, created = Season.objects.get_or_create(
        season_year="2024/2025",
        defaults={
            'start_date': date(2024, 8, 1),
            'end_date': date(2025, 5, 31),
            'is_current': True
        }
    )
    if created:
        print(f"✓ Saison créée: {season.season_year}")
    
    players_data = [
        {
            'first_name': 'Karim',
            'last_name': 'Benzema',
            'common_name': 'Karim Benzema',
            'team': teams['FC ISCAE United'],
            'position': 'ST',
            'shirt_number': 9,
            'height_cm': 185,
            'weight_kg': 81,
            'date_of_birth': date(1987, 12, 19),
            'nationality': 'France',
            'overall_rating': 89,
            'pace': 82,
            'shooting': 93,
            'passing': 85,
            'dribbling': 87,
            'defense': 48,
            'physical': 83,
        },
        {
            'first_name': 'Luka',
            'last_name': 'Modric',
            'common_name': 'Luka Modric',
            'team': teams['ISCAE Stars'],
            'position': 'CM',
            'shirt_number': 10,
            'height_cm': 180,
            'weight_kg': 76,
            'date_of_birth': date(1985, 9, 9),
            'nationality': 'Croatia',
            'overall_rating': 86,
            'pace': 75,
            'shooting': 79,
            'passing': 92,
            'dribbling': 87,
            'defense': 72,
            'physical': 74,
        },
    ]
    
    for player_data in players_data:
        player, created = Player.objects.get_or_create(
            common_name=player_data['common_name'],
            defaults=player_data
        )
        if created:
            print(f"✓ Joueur créé: {player.common_name}")

def list_players():
    """Liste tous les joueurs"""
    players = Player.objects.all().select_related('team')
    print("\n=== Liste des Joueurs ===")
    for player in players:
        print(f"{player.common_name} - {player.team.name} ({player.get_position_display()})")
    print(f"\nTotal: {players.count()} joueurs\n")

if __name__ == '__main__':
    print("=== Gestionnaire ISCAE Players ===\n")
    print("Options disponibles :")
    print("1. Ajouter des données d'exemple")
    print("2. Lister les joueurs")
    print("3. Quitter")
    
    choice = input("\nChoisissez une option (1-3): ")
    
    if choice == '1':
        add_sample_data()
    elif choice == '2':
        list_players()
    elif choice == '3':
        print("Au revoir!")
    else:
        print("Option invalide")
