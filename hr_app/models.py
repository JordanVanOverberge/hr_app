from django.db import models

class BonusBerekening(models.Model):
    maandsalaris = models.FloatField()
    dienstjaren = models.IntegerField()
    berekende_bonus = models.FloatField()
    totaal_jaarloon = models.FloatField()
    berekend_op = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Berekening: {self.dienstjaren} jaar - €{self.totaal_jaarloon}"
