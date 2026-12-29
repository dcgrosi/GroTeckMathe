# GroTeck | GT-2912-DD | Neuner-Rückweg | 29.12.2026

Korrektur Dennis: 18 im Gesamtmodul wird 9. D(x)=1+((x-1) mod 9), mathematisch nichtnegativer Rest. T(a,b)=(D(a+b),D(b-a)); auf {1,...,9}² inverse I(s,d)=(D(5(s-d)),D(5(s+d))), weil 2*5=1 mod 9. Verschachtelung: (s,u)=T(a,b), (t,v)=T(c,d), Ausgabe T(s,t) gefolgt von T(u,v). Beispiel (2,3,5,8) → (5,1),(4,3) → (9,8,4,2) → (2,3,5,8). Alle 6561 Eingabetupel aus {1,...,9}^4 tatsächlich enumeriert: 6561 verschiedene Ausgaben, 0 Rückwegfehler. Allgemein bijektiv durch Komposition und Permutation, rekursiv auf 2^n Werte. Keine Rückgewinnung beliebiger unreduzierter Ganzzahlen behauptet. CC bleibt als ungekürztes Vergleichsmodell erhalten. Kein neuer Lean-Lauf.

29.12.2026 | GT-2912-DD | GroTeck
