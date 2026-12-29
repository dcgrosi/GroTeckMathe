# GroTeck | GT-2912-GG | Schattenposition und Neuner-Anschluss | 29.12.2026

Original GroPositionen.lean gelesen: stuecke, GroPositionsformel, GroUmlauftakt. n>=1, k=ceil(n/2), b=1 ungerade bzw. 2 gerade; n=2k-1 bzw. 2k. Neunerpaar T(k,b)=(D(k+b),D(b-k)). Zusatz q=floor((k-1)/9), k=9q+D(k). Rückweg über I(s,u)=(D(5(s-u)),D(5(s+u))), dann k=9q+erste Komponente. Beispiel n11: 232=144+55+21+8+3+1, k6,b1,q0, T=(7,4); n29 k15,b1,q1, gleiche Anzeige. 1000 Positionen mit exakten BigInt-Fibonacciwerten und Originalzerlegung unabhängig geprüft, 0 Fehler; 976 Schattenrest-Vergleiche n/n+24, 0 Fehler. Ohne q nur 18 Ausgaben, mit q eindeutig. Paaranzeige hat exakte Periode18, Schattenrest Periode24 (nicht als gleichsetzen). q ist vorgeschlagene Zusatzinformation, keine nachgewiesene globale Kostenminimalität. Originale unverändert; kein neuer Lean-Lauf, keine Original-Netzwerksoftware ausgeführt.

29.12.2026 | GT-2912-GG | GroTeck
