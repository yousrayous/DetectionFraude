from django.db import models
from django.contrib.auth.models import User




    

class Classeur1(models.Model):
    count_4 = models.IntegerField()
    count_5 = models.IntegerField()
    dominica = models.CharField(max_length=100)
    united_states = models.CharField(max_length=100)
    albania = models.CharField(max_length=100)
    solde_compte = models.DecimalField(max_digits=10, decimal_places=2)
    appels_passes = models.IntegerField()
    sms_envoyes = models.IntegerField()
    donnees_consommees_gb = models.FloatField()
    code_postal = models.CharField(max_length=20)
    annee = models.IntegerField()
    mois = models.IntegerField()
    jour = models.IntegerField()
    heure = models.IntegerField()
    minute = models.IntegerField()
    seconde = models.IntegerField()
    activite_suspecte = models.BooleanField()

    
class Meta:
        db_table = 'Classeur1'  # Assurez-vous que le nom de table correspond à celui dans la base de données
