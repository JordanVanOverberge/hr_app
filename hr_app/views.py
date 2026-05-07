from django.shortcuts import render
from .models import BonusBerekening

def bereken_view(request):
    context = {}
    if request.method == 'POST':
        # I
        salaris = float(request.POST.get('salaris', 0))
        jaren = int(request.POST.get('dienstjaren', 0))

        # formule
        bonus = salaris * (jaren * 0.10)
        totaal = (salaris * 12) + bonus

        # save
        berekening = BonusBerekening(
            maandsalaris=salaris,
            dienstjaren=jaren,
            berekende_bonus=bonus,
            totaal_jaarloon=totaal
        )
        berekening.save()

        # metadata
        context = {
            'salaris': salaris,
            'jaren': jaren,
            'bonus': bonus,
            'totaal': totaal,
            'berekend': True
        }
    
    return render(request, 'hr_app/formulier.html', context)
