30.12.2026	GT-MILL-PRUEFSATZ-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentlicher Forschungsanschluss
# Sieben Übersetzungen + fünf Bedingungen + vorhandene Prüfsätze

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Forschungsimpuls Dennis; mathematische Ausarbeitung und Gegenprobe Navi. Originalformel C=F(A,B), Auswahlformel C*=argmin K(C|A,B) über C∈Z(A,B); Original unverändert. [Fünferfassung](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/README.md), [Originalübersetzungen](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/Sieben-Uebersetzungen.md). Kein neuer allgemeiner Millennium-Beweis.

## Zuordnung
| Fachfrage / Grundsprache | vorhandene Sätze (tatsächliche Aussage aus GitHub) | Anschluss und Grenze |
|---|---|---|
| P vs NP / Finden und Überprüfen | [GroHinreichend](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroRaetselAbnahme.lean), [GroMinimumMitSinn](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroSinn.lean) | Hinreichende Darstellung und Minimum einer nichtleeren endlichen Kandidatenliste; keine polynomielle Suche für beliebige NP-Probleme. |
| Riemann / Zusammenhang von Zahlenstrukturen | [GroEinzigeRuhestellePlus, GroRueckwegPlus](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroKugelVerbund.lean), GroHinreichend | Fixpunkt einer expliziten Spiegelung eindeutig, aber Symmetrie einer Menge erzwingt nicht jeden Punkt als Fixpunkt. Die symmetrische Menge {1/4,3/4} ist ein Gegenmodell zur Schlussregel. |
| Hodge / Erkennen und Darstellen | [AntwortKriterium, ZweiKnoten](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroModulkette.lean) | Existenz einer hinreichenden Auswertung, unten exakte lineare Instanz; kein Beweis, dass algebraische Zyklen alle rationalen Hodge-Klassen erzeugen. |
| Poincaré / Eigenschaften und Gesamtstruktur | GroRueckweg aus GroRaetselAbnahme; [GroSchattenRueckweg](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroRaetselVerbund.lean) | Injektivität äquivalent zu Rückweg auf dem Bild; keine Homöomorphieaussage über 3-Mannigfaltigkeiten. Extern gelöster Kontrollfall. |
| Yang–Mills / Zustandsunterschied und Verbindung | GroMinimumMitSinn und GroPaarEindeutig | Endliches Minimum und Rekonstruktion aus Summe/Differenz; positive untere Schranke im Kontinuum und Existenz der QFT fehlen. |
| Navier–Stokes / Veränderung durch wirkende Beziehungen | [Kettensatz, VerlustBleibt](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroModulkette.lean), [gro_mengenerhaltung_disjunkt](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroMengenerhaltung.lean) | Informations-/Mengenerhaltung ist keine Regularitätsabschätzung; glatte Scherströmung ist nur eine Sonderklasse. |
| BSD / dieselbe Information aus zwei Betrachtungsrichtungen | ZweiKnoten, KopieReichtNicht, GroPaarEindeutig | Zwei Darstellungen können sich ergänzen; Gleichheit von Rang und Nullstellenordnung folgt nicht allein aus zwei Darstellungen. |

GroFuenfBedingungen und GroMinimumMitSinn prüfen den definierten booleschen Filter und die anschließende endliche Minimierung. Sie liefern nicht selbst die fünf fachlichen Bedingungen in einem neuen Problem. GroKette.AlleFragen unterscheidet vollständigen Rückweg von Erhaltung nur einer Frage.

## Neue genaue Brücke: Welche lineare Frage wird durch zwei oder mehr Beziehungen erhalten?
Gegeben Körper k, Matrix H:k^n→k^m, lineare Zielfrage Q(x)=q·x. Gesucht: Ist Q aus H(x) stets bestimmbar?
Satz: Q=g∘H für eine Auswertung g genau dann, wenn ker(H)⊆ker(Q), genau dann, wenn q im Zeilenraum von H liegt.
Beweis: Bei H(x)=H(y) gilt H(x−y)=0; bei linearem Q ist Q(x)=Q(y) genau dann, wenn Q(x−y)=0. Damit ist das Antwortkriterium von GroKette exakt die Kerneinschließung. Diese macht g(Hx)=Q(x) wohldefiniert und linear auf im(H). Durch Ergänzen einer Basis von im(H) zu einer Basis von k^m lässt sich g linear erweitern. Daher gibt es Koeffizienten λ mit Q(x)=λᵀHx, also q=λᵀH. Umgekehrt ergibt jede solche Zeilenkombination eine Auswertung. Das ist elementare lineare Algebra, keine Neuheitsbehauptung. Die Verbindung von GroKette.AntwortKriterium und ZweiKnoten mit linearer Darstellbarkeit ist der neue dokumentierte Anschluss.
Beispiel: x=(a,b,c), H(x)=(a+b,b+c). Q=a−c ist über die Differenz der zwei Summen stets bestimmbar. Die ganze ursprüngliche Dreiergruppe und Q=b sind ohne Zusatzinformation nicht bestimmbar, da für jeden t die Veränderung (t,−t,t) beide Summen unverändert lässt. Das ist "so wenig wie nötig, so viel wie benötigt" als konkreter mathematischer Fall. K ist nur nach Festlegen der verfügbaren Zeilen, Kosten sowie Zielfrage minimierbar.

## Unabhängige endliche Gegenprobe
Für alle 2×3-Matrizen H und alle linearen q über F2 und F3: Kernkriterium und expliziter Zeilenraum getrennt berechnet.
[{"p":2,"total":512,"pass":512,"hinreichend":211},{"p":3,"total":19683,"pass":19683,"hinreichend":5929}]
20.195/20.195 Übereinstimmungen. Allgemeiner Beweis oben; diese Laufzeitprobe bestätigt nur die kleinen endlichen Fälle. Nicht als neue Lean-Kompilierung ausgegeben.

```js
function pruefe(){let out=[]; for(const p of [2,3]){const vectors=Array.from({length:p**3},(_,i)=>[i%p,Math.floor(i/p)%p,Math.floor(i/p**2)%p]);const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0)%p;const key=a=>a.join(",");let total=0,pass=0,hin=0;for(const a of vectors)for(const b of vectors){let kern=vectors.filter(x=>dot(a,x)===0&&dot(b,x)===0);let span=new Set;for(let i=0;i<p;i++)for(let j=0;j<p;j++)span.add(key(a.map((x,k)=>(i*x+j*b[k])%p)));for(const q of vectors){let h=kern.every(x=>dot(q,x)===0);let s=span.has(key(q));total++;if(h)hin++;if(h===s)pass++;}}out.push({p,total,pass,hinreichend:hin});}return out}
console.log(JSON.stringify(pruefe(),null,2))

```

30.12.2026	GT-MILL-PRUEFSATZ-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Beweis im linearen Modell, Gegenprobe bestanden, Fachbrücken offen; öffentliche Forschungsdokumentation


## Zweite geprüfte Runde · GT-MILL-PRUEFRUNDE-02-3012
[Sieben weitere Fachanschlüsse mit Prüfcode](Millennium-Zweite-Pruefsatzrunde.md), öffentlich freigegeben am 30.12.2026: exakter Graphenrang, vollständige Klassifikation normierter Begleitmatrix-Drehphasen, uniforme skalierte Kreislücke und vier weitere Fachmodelle. 4.508 endliche Gegenproben; keine eigene allgemeine Millennium-Lösung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.


## Dauerhafte Archivierung · 30.12.2026
Die zwei öffentlichen Millennium-Prüfrunden mit Beweisen und Gegenproben sowie Prüfsummen sind auf Zenodo archiviert: [DOI 10.5281/zenodo.25772695](https://doi.org/10.5281/zenodo.25772695), Forschungsbericht (CC BY 4.0), Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Der Datensatz ist als Ergänzung zum [Basisbericht](https://doi.org/10.5281/zenodo.25754389) verknüpft. Keine eigene allgemeine Millennium-Lösung oder externe Begutachtung.
