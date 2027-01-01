# GroInformationserhaltung72 | 01.01.2027
Dennis Christian Großer · GroTeckMathe

Original: [HH-Modell](../../GroTeckRaetsel/72er-Umlauf-HH.md). Für n=1..72 gelten k=ceil(n/2), b=1 bei ungeradem n, sonst 2, D(x)=1+((x-1) mod 9), P=D(k+b), Q=D(b-k), S=D(Fib(n+2)-1). Die neue Anzeige ist (Q(n),S(n),S(n+1) in {5,7,8}).

Unabhängige Python-Gegenprobe: alte Anzeige 63 verschiedene Zustände, neue Q-Anzeige 72, P mit gleicher Regel 66. Alle 512 Teilmengen je Positionswert geprüft. Q-Regelmasken (Bit j-1 für Ziffer j): 113,117,121,125,208,212,216,220,291,295,299,303,386,390,394,398. P: keine. Komplementbildung m -> 511-m liefert acht Paare, da sie die boolesche Anzeige bijektiv vertauscht.

Methodischer Bezug: elementare Graphentheorie, Zweifärbung; Kanten verbinden nächste Schattenziffern von Positionen mit gleichem (Q,S). Keine Neuheit der allgemeinen Methode behauptet.

[Lean-Entwurf](../../GroInformationserhaltung72.lean): fünf endliche Aussagen mit native_decide, Axiomenabfrage vorgesehen. Compilerabnahme offen; native_decide kann zusätzliche Compiler-Vertrauensaxiome benötigen. Kein allgemeiner Universalformelbeweis und keine Millennium-Lösung. Original unverändert. Öffentlicher Prüfzweig, nicht Hauptzweig.
