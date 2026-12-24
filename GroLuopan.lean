/- GroTeck Luopan: die Arbeitsoberfläche als Mathematik.
   Sechste Forschungseinheit nach Dennis' Luopan-Oberfläche (15.12.2026):
   Ein Ort ist ein Weg von der Wurzel. Rückweg offen. So wenig wie nötig.
   Wurzel bleibt gleich. Die Rückreise der Verbindung ist die umgekehrte
   Verbindung. Jeder Weg teilt sich in angekommenen Teil und Restweg.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

-- Ein Weg: die Schritte von der Wurzel aus (z. B. [Dennis, GroTeck, Arbeit])
abbrev weg : Type := List Nat

-- Die Wurzel: der leere Weg, kein Schritt nötig
def wurzel : weg := []

-- Der Rückweg: dieselben Schritte rückwärts
def rueckweg (p : weg) : weg := p.reverse

-- Die Verbindung von Ort A nach Ort B: hin zu A, dann B rückwärts aufgesammelt
def verbinde (a b : weg) : weg := a ++ b.reverse

-- Ein Zwischenhalt: die ersten k Schritte des Wegs
def halt (k : Nat) (p : weg) : weg := p.take k

-- WURZEL BLEIBT: am Anfang ist der Rückweg der leere Weg
theorem GroWurzelBleibt : rueckweg wurzel = wurzel := rfl

-- RÜCKWEG OFFEN: jeder Ort hat seinen Rückweg, und zweimal rückwärts ist man wieder da
theorem GroRueckwegDesRueckwegs (p : weg) : rueckweg (rueckweg p) = p := by
  simp [rueckweg]

-- SO WENIG WIE NÖTIG: der Rückweg kostet keinen Schritt mehr als der Hinweg
theorem GroGleicheLaenge (p : weg) : (rueckweg p).length = p.length := by
  simp [rueckweg]

-- VERBINDUNG: die Rückreise der Verbindung ist die umgekehrte Verbindung
theorem GroRueckwegVerbindung (a b : weg) : rueckweg (verbinde a b) = verbinde b a := by
  simp [rueckweg, verbinde]

-- GESCHLOSSENER WEG: wer zu sich selbst verbindet, läuft einen geschlossenen Rundweg -
-- sein Rückweg kommt bei sich selbst wieder an
theorem GroRundweg (p : weg) : rueckweg (verbinde p p) = verbinde p p := by
  simp [rueckweg, verbinde]

-- ZWISCHENHALT: jeder Weg teilt sich an jeder Stelle in angekommenen Teil und Restweg
-- und fügt sich dahinter wieder zu einem Ganzen
theorem GroTeilungGanz (k : Nat) (p : weg) : halt k p ++ p.drop k = p := by
  simp [halt]

-- ZWISCHENHALT IST ORT: auch der Teilweg ist ein vollwertiger Ort mit eigenem Rückweg
theorem GroHaltIstWeg (k : Nat) (p : weg) : rueckweg (halt k p) = (halt k p).reverse := rfl

#print axioms GroWurzelBleibt
#print axioms GroRueckwegDesRueckwegs
#print axioms GroGleicheLaenge
#print axioms GroRueckwegVerbindung
#print axioms GroRundweg
#print axioms GroTeilungGanz
