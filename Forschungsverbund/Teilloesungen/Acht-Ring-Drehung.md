29.12.2026	GT-R06-ACHT-DREHVERBUND-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche mathematische Teiluntersuchung
# Fünfer-/Zehner-Drehung → Acht, Ring und räumliche Trennung

Dennis Christian Großer  
ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

Auftrag Dennis 29.12.2026 23:48 MEZ: „Ja cool dann mach mal immer so weiter“. Ausgangspunkt: [Zwei-Drei-Drehkonstruktion](ZweiDrei-Drehung.md), [R-06-Original](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/R-06/ENTWURF.md), [Doppelhelix-Original](https://github.com/dcgrosi/GroTeckMathe/blob/main/Doppelhelix.md), [Neunerachse](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroNeunerachse.md) und [Ringentfaltung](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroRingentfaltung.md). Neue konstruktive Modellanschlüsse durch Navi. Keine fachliche Neuheitsbehauptung, keine Behauptung, die ursprüngliche Animation oder ein physikalisches System neu bewiesen zu haben.

## 1. Gegeben – gesucht – Formel: eine Acht und ihr Rückweg

Gegeben: φ²=φ+1, R(x,y)=(y,φy−x), Ordnung 10, Q=x²−φxy+y² invariant. Der Start (1,0) liegt auf Q=1. Gesucht: Kann daraus eine Acht konstruiert werden? Wann treffen sich zwei unterschiedliche Zustände in der Darstellung?

Aus der vorigen Koordinatentransformation X=x−φy/2, Y=c·y mit c=√(1−φ²/4)>0 folgt X²+Y²=1. Konstruktionswahl (Bezug von zwei Koordinaten):
F(X,Y)=(Y,2XY).
Mit X=cos t, Y=sin t wird F(t)=(sin t,sin 2t), die bekannte Lissajous-Acht. Keine frei vorgegebene Eckenzahl oder Winkelwahl nötig; die Abbildung F selbst ist ein zusätzlicher gewählter Modellbezug.

In den ursprünglichen algebraischen Koordinaten kann man ohne Quadratwurzeln im Rechenweg dieselbe Kurve einheitlich skaliert darstellen:
G(x,y)=(y,y·(2x−φy))=(1/c)·F(X,Y).

**Kreuzung und Rückweg:** t=0 und t=π liefern beide (0,0), aber Ausgangszustände (1,0) und (−1,0). Die Tangenten von F sind (1,2) bzw. (−1,2); sie sind nicht parallel. Es ist eine echte Kreuzung der dargestellten Kurve, kein automatisch verbundener Graphknoten. Es gibt keine weiteren verschiedenen Zeiten modulo 2π mit gleicher Anzeige: aus sin t=sin t' folgt entweder t'=t modulo 2π oder t'=π−t modulo 2π. Im zweiten Fall muss sin2t=−sin2t gelten, also sin2t=0; verschiedene Zeiten bleiben nur 0/π. 

Exakte Probe mit u+vφ: alle zehn R-Zustände ab (1,0) sind unterschiedlich; nur neun verschiedene G-Anzeigen. **Einziges Kollisionspaar k=0 und k=5**, exakt am Nullpunkt. Das verknüpft R-06 mit R-04/U01/U03 und dem Goldenen Blitz: Ziel „Bildpunkt“ braucht keine weitere Information, Ziel „ursprünglicher Zustand“ erfordert am Treffpunkt ein Unterscheidungsbit oder den ursprünglichen Zustand. Ein Vorzeichen des X-Wertes genügt für genau diese Zehnerbahn; kein Beweis einer physikalischen Berührung oder Lernwirkung. Für die kontinuierliche Abbildung gibt es ebenfalls genau zwei Urbilder am Ursprung innerhalb eines Umlaufs.

## 2. Zwei Ringperioden: nicht alle Punkte durchrechnen

Gegeben: die Paarperioden L_j=24·3^j im jeweiligen untersuchten Modulo-Modell (hier als vorausgesetzte Periodenformel, nicht neu bewiesen) und die Drehordnung 10 aus R-02. Gesucht: kleinster gemeinsamer Rückkehrschritt des geordneten Zustandsverbunds (beide Teilzustände gleichzeitig wie am Anfang). Für einen nichtverschwindenden Drehzustand und die festgelegte periodische Paarbahn ist er
kgV(L_j,10)=5 L_j=120·3^j, denn ggT(24·3^j,10)=2.
120,360,1080,3240,9720,…; Endquersumme 3 für j=0, danach 9. Kein Durchrechnen der Umläufe notwendig. Die fünf ersten Fälle exakt gegengeprüft. Ebenfalls kgV(48,10)=240 für die **Orientierung** des ursprünglichen 48er-Modells und neue 10er-Drehung; keine räumliche Ortsrückkehr behauptet.

Ein gemeinsamer Halbwechsel ist unter denselben Schrittindizes nicht möglich, wenn beide Teilphasen jeweils den halben Umlauf verlangen:
k≡L_j/2 mod L_j (gerade),
k≡5 mod10 (ungerade).
Die Paritäten widersprechen sich. Das ist eine Aussage der definierten Phasen, keine universelle Aussage über Spiegelung oder Kopplung.

## 3. Doppelhelix und Berührungsbedingung

Im Originalvideo sind die Punkte zum gleichen Schritt C+D und C−D, Betrag D=68, also Abstand 136. Übereinstimmende Quersummen machen diesen geometrischen Abstand nicht null.
Konstruktive gerade Achsen-Variante als nächster Modellanschluss:
H₊(t)=(r cos t,r sin t,h t), H₋(t)=(−r cos t,−r sin t,h t), r>0.
Bei gleichem t haben die Arme Abstand 2r; wenn h≠0, erzwingt Gleichheit der Höhen t=t'. Also sind die Arme sogar bei unterschiedlichen Parametern disjunkt. Bei h=0 haben beide dieselbe Kreisbahn, phasenverschoben um π; es handelt sich dann nicht um eine echte räumliche Helix. Soll bei gleichem t ein echter Berührungspunkt entstehen, muss in diesem symmetrischen Modell der Radius dort null sein (oder eine andere räumliche Kopplungsregel definiert werden). Eine Querverbindung kann als Kante zwischen unterschiedlichen Punkten definiert werden, ohne sie gleichzusetzen. 

Damit sind eine Acht, ein konkretes Doppelhelix-Modell und eine Berührungs-/Unterscheidungsbedingung **konstruktiv** beschrieben. Die allgemeine Entstehung aus der reinen Zahlenregel ohne Modellabbildung, beliebige gekrümmte Mittellinien und Lernwirkung bleiben offen. Keine tatsächliche räumliche Berührung im ursprünglichen Video behauptet.

## Prüfung und Rückweg
[Exaktprogramm](Acht-Ring-Drehung.mjs) · [tatsächliche Ausgabe](Acht-Ring-Drehung-Ergebnisse.json). JS-Ausführung erfolgreich, keine numerische Winkelsuche oder neue Lean-Ausführung. 10 Ausgangszustände, 9 Anzeigen, genau ein Kollisionspaar; fünf gemeinsame Ringperioden und Paritätsbedingungen geprüft, 48/10-Phasenrückweg 240. Helix-Beweis analytisch unter den angegebenen Bedingungen, nicht als Messung oder Simulation des Videos ausgegeben. Keine Neuheitsbehauptung.
29.12.2026	GT-R06-ACHT-DREHVERBUND-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Konstruktive Modellanschlüsse exakt/analytisch geprüft; öffentlich freigegebene Teillösung

30.12.2026 · Freigegeben durch Dennis Christian Großer · ORCID 0009-0001-0727-9505 · [Öffentliches Teillösungsregister](README.md). Bekannte Mathematik, Modellbeweis und unabhängige Anerkennung bleiben getrennt.
