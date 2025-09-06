#bruk av ferdig funksjon

startbelop = float(input("Skrive en startbelop : "))
antall_aar = int(input("skrive aar : "))
rente_prosent = (4.5 / 100)

nytt_belop_ett_aar = 1.0 + (rente_prosent/100.0)
resultat = startbelop*(nytt_belop_ett_aar**antall_aar)


print(f"Beløpet '{startbelop}' etter antall_år '{antall_aar}' blir: {round(resultat,2)}")
