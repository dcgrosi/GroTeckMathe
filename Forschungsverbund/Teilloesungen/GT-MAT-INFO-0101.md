# GroInformationserhaltung72 | 01.01.2027
Dennis Christian Großer · GroTeckMathe

Original: [HH-Modell](../../GroTeckRaetsel/72er-Umlauf-HH.md). Für n=1..72 gelten k=ceil(n/2), b=1 bei ungeradem n, sonst 2, D(x)=1+((x-1) mod 9), P=D(k+b), Q=D(b-k), S=D(Fib(n+2)-1). Die neue Anzeige ist (Q(n),S(n),S(n+1) in {5,7,8}).

Unabhängige Python-Gegenprobe: alte Anzeige 63 verschiedene Zustände, neue Q-Anzeige 72, P mit gleicher Regel 66. Alle 512 Teilmengen je Positionswert geprüft. Q-Regelmasken (Bit j-1 für Ziffer j): 113,117,121,125,208,212,216,220,291,295,299,303,386,390,394,398. P: keine. Komplementbildung m -> 511-m liefert acht Paare, da sie die boolesche Anzeige bijektiv vertauscht.

Methodischer Bezug: elementare Graphentheorie, Zweifärbung; Kanten verbinden nächste Schattenziffern von Positionen mit gleichem (Q,S). Keine Neuheit der allgemeinen Methode behauptet.

[Lean-Entwurf](../../GroInformationserhaltung72.lean): fünf endliche Aussagen mit native_decide, Axiomenabfrage vorgesehen. Compilerabnahme offen; native_decide kann zusätzliche Compiler-Vertrauensaxiome benötigen. Kein allgemeiner Universalformelbeweis und keine Millennium-Lösung. Original unverändert. Öffentlicher Prüfzweig, nicht Hauptzweig.

## Nachtrag – Abnahme und Übernahme 01.01.2027
Der oben beschriebene offene Stand ist historisch. [Lean](https://github.com/dcgrosi/GroTeckMathe/actions/runs/53064960095) und [Modulwerkstatt](https://github.com/dcgrosi/GroTeckMathe/actions/runs/53064960105) am PR-Head 579eb451c43aaf1a201b29bf0637026b804b4d29 erfolgreich. Dennis hat die Übernahme freigegeben, [PR #95](https://github.com/dcgrosi/GroTeckMathe/pull/95) gemergt (be8a5939edec4ee0cd96b35ee598e2c56e95d12e). Lean-Blob 42d237d439a92f1995805556f1edb2cbb651f41a im Hauptzweig exakt identisch; kein neuer CI-Lauf. Vertrauensaxiome durch native_decide bleiben; keine allgemeine Rätsellösung. [W-01](../../GroTeckRaetsel/W-01/README.md) beschreibt die davon getrennte Wahrscheinlichkeits-Gegenprobe unter expliziter Gleichverteilung.
