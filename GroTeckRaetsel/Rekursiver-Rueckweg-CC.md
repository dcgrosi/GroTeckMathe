# GroTeck | GT-2912-CC | Rekursiver Rückweg | 29.12.2026

T(a,b)=(a+b,b-a). Für vier Eingaben: (s,u)=T(a,b), (t,v)=T(c,d), Ausgabe T(s,t) gefolgt von T(u,v). Rückweg in umgekehrter Reihenfolge mit Paritätsprüfung an jedem Knoten. Beispiel (2,3,5,8) → (18,8,4,2) → (2,3,5,8). Test: 2401 Ausgangstupel [-3,3]^4, unabhängige Vorwärtstabelle; alle 390625 Ausgabetupel [-12,12]^4 verglichen, 2401 gültig, 388224 ungültig im begrenzten Modell, 0 Abweichungen. Allgemeine Injektivität folgt aus Komposition injektiver Abbildungen und Permutation; rekursive Erweiterung auf 2^n Eingaben durch Induktion möglich. Keine Kompression behauptet, vier Eingaben bleiben vier Ausgaben. Kein neuer Lean-Lauf, Originalmodule unverändert. Rückweg: Rueckwegmodul-Gegenprobe-BB.md.

29.12.2026 | GT-2912-CC | GroTeck
