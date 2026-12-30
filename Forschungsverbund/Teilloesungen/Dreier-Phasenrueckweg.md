# Direkter Dreier-Phasenrückweg in der Zwei-Drei-Kette

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Ausarbeitung und Gegenprobe: Navi. Forschungsimpuls: Dennis’ Frage nach eindeutigen Kandidaten und seiner unendlichen Zwei-Drei-Kette. Prüflauf 30.12.2026, 10:07 MEZ. Öffentliche Freigabe durch Dennis am 30.12.2026, 10:46 MEZ.

**Gesucht:** n (ab Index 0) in der festen Bahn, 0≤n<L_k. **Gegeben:** vollständiges Restpaar v=(a,b) mod 3^k, Start x₀=(2,3), M=[[0,1],[1,1]], k≥1. **Formel:** L_j=8·3^(j−1); aus dem [bereits dokumentierten Ringbeweis](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Sunny-Allgemeine-Ringverteilung.md) folgt M^L_j=I+3^j B_j, B_j≡B=[[1,1],[1,2]] mod3. Die [Kindringindex-Teilantwort](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Addition-Kindring-Teilantworten.md) beweist die Verschiebungsklassen; hier wird daraus die konkrete Phase der festen Originalstartbahn zurückgerechnet.

1. Bestimme auf der 8er-Grundbahn modulo3 die eindeutige Phase n₁ (falls v mod3=(0,0), kein gültiger Zustand).
2. Ist n_j bekannt, setze w=M^n_j x₀ mod 3^(j+1). Die drei möglichen Phasen der nächsten Ebene sind n_j+d L_j, d∈{0,1,2}. Ihre Paare sind w+d·3^j B_j w mod3^(j+1), weil die quadratischen Terme durch 3^(j+1) teilbar sind.
3. Berechne r=(v−w)/3^j mod3 koordinatenweise (die Differenz ist durch 3^j teilbar), Δ=Bw mod3. Da B invertierbar mod3 und w primitiv ist, ist mindestens eine Δ-Koordinate ungleich null. Wähle eine solche Koordinate i und setze d=r_i Δ_i mod3 (jede Nichtnull-Ziffer ist ihr eigenes Inverses mod3). Prüfe auch die zweite Koordinate r=dΔ. Bei Widerspruch ist das Eingabepaar nicht auf dieser Bahn; ansonsten n_(j+1)=n_j+dL_j.
4. Induktion über j ergibt eine eindeutige Phase bei jeder endlichen Ebene. Die zehnfachen oder größeren Ringumläufe werden nicht einzeln aufgezählt: höchstens acht Grundzustände und k−1 Hebungen, jeweils ein ternärer Phasenwert. Bei Implementierung modulo 3^k kann man M^L_j durch Kubieren fortschreiben und w mit höchstens zwei Matrixanwendungen je Ebene aktualisieren. Dies sind O(k) Matrixoperationen, nicht O(k) Bitoperationen; keine globale Laufzeitoptimalität behauptet. Für die absolute unendliche Kettenposition fehlt weiterhin die Umlaufzahl; reduzierte Einzelanzeigen sind ebenfalls nicht hinreichend.

**Prüfbeispiel:** k=12, m=531441, L=1417176; v=(530305,332182). Ergebnis n=987654. Die elf neuen Phasenziffern lauten 0,1,1,0,0,1,1,2,0,0,2 (von kleinster zur größten Stelle). 320 vollständige gültige Bahnzustände in k=1…4, 45 zusätzliche gültige Stichproben bei k=5,8,12,24,64: 365/365 korrekte Phasen. 7.060 nicht zur Normschale gehörende Paare in k=1…4 korrekt abgewiesen. Prüfung mit exakten BigInt-Resten. Der allgemeine Beweis ist die obige Induktion; die Stichproben sind Gegenproben, keine externe Neuheitsfeststellung. Noch nicht in Lean formalisiert.

### Reproduzierbare Gegenprobe (JavaScript)
```js
const mod=(a,m)=>(a%m+m)%m;
const mul=(A,B,m)=>[mod(A[0]*B[0]+A[1]*B[2],m),mod(A[0]*B[1]+A[1]*B[3],m),mod(A[2]*B[0]+A[3]*B[2],m),mod(A[2]*B[1]+A[3]*B[3],m)];
const app=(A,v,m)=>[mod(A[0]*v[0]+A[1]*v[1],m),mod(A[2]*v[0]+A[3]*v[1],m)];
const M=[0n,1n,1n,1n],I=[1n,0n,0n,1n],start=[2n,3n];
const pow=(n,m)=>{let r=I,a=M;while(n){if(n%2n)r=mul(r,a,m);a=mul(a,a,m);n/=2n}return r};
const phase=(v,k)=>{let m=3n**BigInt(k),L=8n,layer=3n,n=-1n,w=null;
  for(let r=0n;r<8n;r++){let p=app(pow(r,3n),start,3n);if(p.every((x,i)=>x===mod(v[i],3n))){n=r;w=app(pow(r,m),start,m);break;}}
  if(n<0n)return null;
  let A=pow(8n,m),digits=[];
  for(let j=1;j<k;j++){const next=layer*3n,z=app(A,w,m),D=z.map((x,i)=>mod(x-w[i],next)/layer),r=v.map((x,i)=>mod(x-w[i],next)/layer);
    if(v.some((x,i)=>mod(x-w[i],layer)!==0n)||D.every(x=>x===0n))throw Error("invariant");
    const c=D.findIndex(x=>x!==0n),d=mod(r[c]*D[c],3n);
    if(r.some((x,i)=>x!==mod(d*D[i],3n)))return null;
    digits.push(Number(d));for(let l=0n;l<d;l++)w=app(A,w,m);
    n+=d*L;A=mul(mul(A,A,m),A,m);L*=3n;layer=next;
  }
  if(v.some((x,i)=>mod(x,m)!==w[i]))return null;return {n,digits};
};
let exact=0,rejected=0;
for(let k=1;k<=4;k++){const m=3n**BigInt(k),L=8n*3n**BigInt(k-1);let x=start.map(n=>n%m);
  for(let n=0n;n<L;n++){if(phase(x,k)?.n!==n)throw Error("phase");exact++;x=app(M,x,m);}
  for(let a=0n;a<m;a++)for(let b=0n;b<m;b++){if(![1n,m-1n].includes(mod(b*b-a*b-a*a,m))){if(phase([a,b],k)!==null)throw Error("reject");rejected++;}}
}
let samples=0;
for(const k of [5,8,12,24,64]){const m=3n**BigInt(k),L=8n*3n**BigInt(k-1);
  for(const n of [0n,1n,3n,27n,L/3n,L/2n,L-2n,L-1n,98765432123456789n%L]){const x=app(pow(n,m),start,m);if(phase(x,k)?.n!==n)throw Error("sample");samples++;}
}
const v=app(pow(987654n,531441n),start,531441n);
console.log({exact,rejected,samples,pair:v.map(String),phase:String(phase(v,12).n),digits:phase(v,12).digits});
```
Originale und vorherige Prüfstände bleiben erhalten. Rückweg: [Universalformel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/Universalformel.md) · [Matherätsel-Gesamtregister](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Gesamtregister.md) · [Schattenketten-Positionsformel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/Schattenketten-Positionsformel.md). R-04/U01/U03, R-06; keine Lösung allgemeiner Millennium-Probleme.
30.12.2026	GT-MAT-DREIER-RUECKWEG-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Schriftlicher Beweis und Gegenprobe; öffentlich freigegeben, Lean-Formalisierung offen.


## Lean-Abnahme · 30.12.2026 · GT-MAT-DREIER-RUECKWEG-3012
[GroDreierPhasenrueckweg.lean](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroDreierPhasenrueckweg.lean): 28 Theoreme, darunter allgemeine Matrixhebung, tatsächliche Paariteration, direkter ganzzahliger ternärer Decoder, eindeutige Ringposition und Minimalperiode für jede endliche Dreier-Ebene der festen Startbahn (2,3). Lokaler Lean-4.37.1-Lauf und [GitHub-Gegenprüfung](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52725738191) erfolgreich: 45/45 Dateien, 28 Axiomabfragen ohne sorryAx. [PR #88](https://github.com/dcgrosi/GroTeckMathe/pull/88) nach Dennis' Freigabe am 30.12.2026, 10:57 MEZ gemergt (449b26fa39f93280b5eafe935bc86e03be03f57f). Die JavaScript-Implementierung selbst wurde nicht in Lean verifiziert; keine absolute Position der unendlichen Kette oder Lösung eines allgemeinen Millennium-Problems. Hauptzweig-Gegenprüfung separat. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial.

[Hauptzweig-Prüfung 52726020645](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52726020645) nach Übernahme erfolgreich. Lean-Datei auf main identisch zurückgelesen.
