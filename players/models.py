from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import date

class Team(models.Model):
    """Représente une équipe ISCAE"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    badge_url = models.URLField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True)
    founded_year = models.IntegerField(blank=True, null=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Player(models.Model):
    """Modèle représentant un joueur avec ses données de base"""

    POSITION_CHOICES = [
        ('GK', 'Gardien'),
        ('CB', 'Défenseur Central'),
        ('LB', 'Arrière Gauche'),
        ('RB', 'Arrière Droit'),
        ('LWB', 'Ailier Gauche Défensif'),
        ('RWB', 'Ailier Droit Défensif'),
        ('CM', 'Milieu Central'),
        ('CDM', 'Milieu Défensif'),
        ('CAM', 'Milieu Offensif'),
        ('LM', 'Milieu Gauche'),
        ('RM', 'Milieu Droit'),
        ('ST', 'Attaquant'),
        ('CF', 'Avant-Centre'),
        ('LW', 'Ailier Gauche'),
        ('RW', 'Ailier Droit'),
    ]

    FOOT_CHOICES = [
        ('L', 'Gauche'),
        ('R', 'Droit'),
    ]

    WORKRATE_CHOICES = [
        ('Low', 'Faible'),
        ('Med', 'Moyen'),
        ('High', 'Élevé'),
    ]

    # Informations de base
    player_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    common_name = models.CharField(max_length=100, unique=True)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')

    # Données physiques
    position = models.CharField(max_length=10, choices=POSITION_CHOICES)
    shirt_number = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(99)])
    height_cm = models.IntegerField(help_text="Hauteur en centimètres")
    weight_kg = models.IntegerField(help_text="Poids en kilogrammes")

    # Dates et nationalité
    date_of_birth = models.DateField()
    nationality = models.CharField(max_length=50)
    birth_place = models.CharField(max_length=100, blank=True)

    # ⭐ NOUVEAUX ATTRIBUTS (Style PES)
    overall = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Note globale (0-100)"
    )

    attacking = models.IntegerField(default=50, validators=[MinValueValidator(1), MaxValueValidator(100)])
    dribbling = models.IntegerField(default=50, validators=[MinValueValidator(1), MaxValueValidator(100)])
    defending = models.IntegerField(default=50, validators=[MinValueValidator(1), MaxValueValidator(100)])
    passing = models.IntegerField(default=50, validators=[MinValueValidator(1), MaxValueValidator(100)])
    physicality = models.IntegerField(default=50, validators=[MinValueValidator(1), MaxValueValidator(100)])
    goalkeeping = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])

    # Image et données supplémentaires
    image_url = models.URLField(blank=True, null=True)
    preferred_foot = models.CharField(
        max_length=1,
        choices=FOOT_CHOICES,
        default='R'
    )
    work_rate_attack = models.CharField(
        max_length=20,
        choices=WORKRATE_CHOICES,
        default='Med'
    )
    work_rate_defense = models.CharField(
        max_length=20,
        choices=WORKRATE_CHOICES,
        default='Med'
    )

    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-overall', 'common_name']
        indexes = [
            models.Index(fields=['team', '-overall']),
            models.Index(fields=['position']),
            models.Index(fields=['common_name']),
        ]

    def __str__(self):
        return f"{self.common_name} ({self.team.name})"

    def get_age(self):
        """Calcule l'âge du joueur"""
        today = date.today()
        return (today - self.date_of_birth).days // 365

class Season(models.Model):
    """Saison de ligue ISCAE"""
    season_year = models.CharField(max_length=9, unique=True)
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-season_year']
    
    def __str__(self):
        return self.season_year


class PlayerStatistics(models.Model):
    """Statistiques détaillées d'un joueur pour une saison"""
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='statistics')
    season = models.ForeignKey(Season, on_delete=models.CASCADE)
    
    appearances = models.IntegerField(default=0)
    minutes_played = models.IntegerField(default=0)
    
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    shots = models.IntegerField(default=0)
    shots_on_target = models.IntegerField(default=0)
    
    total_passes = models.IntegerField(default=0)
    accurate_passes = models.IntegerField(default=0)
    key_passes = models.IntegerField(default=0)
    
    tackles = models.IntegerField(default=0)
    blocks = models.IntegerField(default=0)
    interceptions = models.IntegerField(default=0)
    clearances = models.IntegerField(default=0)
    
    fouls_committed = models.IntegerField(default=0)
    fouls_suffered = models.IntegerField(default=0)
    yellow_cards = models.IntegerField(default=0)
    red_cards = models.IntegerField(default=0)
    
    dribble_attempts = models.IntegerField(default=0)
    dribble_success = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['player', 'season']
        ordering = ['-season']
    
    def __str__(self):
        return f"{self.player.common_name} - {self.season.season_year}"
    
    @property
    def pass_accuracy(self):
        """Calcule le pourcentage de passes réussies"""
        if self.total_passes == 0:
            return 0
        return round((self.accurate_passes / self.total_passes) * 100, 2)


class TeamStanding(models.Model):
    """Classement des équipes pour une saison"""
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='standings')
    season = models.ForeignKey(Season, on_delete=models.CASCADE)

    # Matchs
    matches_played = models.IntegerField(default=0)
    wins = models.IntegerField(default=0)
    draws = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)

    # Points et buts
    points = models.IntegerField(default=0, help_text="Points (victoire=3, match nul=1)")
    goals_for = models.IntegerField(default=0, help_text="Buts marqués")
    goals_against = models.IntegerField(default=0, help_text="Buts encaissés")

    # Cartons
    yellow_cards = models.IntegerField(default=0)
    red_cards = models.IntegerField(default=0)

    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['team', 'season']
        ordering = ['-points', '-goals_for']

    def __str__(self):
        return f"{self.team.name} - {self.season.season_year}"

    @property
    def goal_difference(self):
        """Différence de buts"""
        return self.goals_for - self.goals_against
