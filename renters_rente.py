def belop_etter_antall_aar(startbelop, rente_prosent, antall_aar):
    nytt_belop_ett_aar = 1.0 + (rente_prosent/100.0)
    resultat = startbelop*(nytt_belop_ett_aar**antall_aar)
    return resultat

print(belop_etter_antall_aar(100,1,5))