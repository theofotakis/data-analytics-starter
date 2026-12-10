# Data Analytics Starter — Αρχειοθήκη

Starter kit για το έργο **Data Analytics (Q1 2027)** — καταγραφή αναγκών reporting από το SoftOne, ανάλυση αρχικών αναφορών και προετοιμασία της πρώτης συνεδρίας με το finance team και τον CFO.

> **Σημαντικό:** Το repo περιέχει μόνο πρότυπα (templates) και συνθετικά δείγματα δεδομένων. Δεν περιέχει πραγματικά δεδομένα της εταιρείας, πραγματικά ονόματα αναφορών, εξαγωγές από το SoftOne ή διαπιστευτήρια.

## Τι περιέχει

| Φάκελος / Αρχείο | Περιεχόμενο |
|---|---|
| `notebooks/01-report-inventory.ipynb` | Notebook: φόρτωση και καταμέτρηση του πίνακα αναφορών ανά συχνότητα και κοινό |
| `src/cleaning.py` | Καθαρισμός δεδομένων (στήλες, ελληνικές ημερομηνίες, κενά) |
| `src/report_summary.py` | Σύνοψη dataframe (γραμμές, nulls, αριθμητικά, top τιμές) |
| `src/charts.py` | Γραφήματα (μπάρες, μηνιαία τάση) με matplotlib |
| `templates/data-dictionary.md` | Πρότυπο λεξικού δεδομένων |
| `templates/report-requirements.md` | Πρότυπο καταγραφής απαιτήσεων ανά αναφορά |
| `templates/first-session-notes.md` | Πρότυπο σημειώσεων πρώτης συνεδρίας |
| `examples/sample-reports.csv` | Συνθετικό δείγμα πίνακα αναφορών (5 γραμμές) |
| `examples/sample-data.csv` | Συνθετικά αριθμητικά δεδομένα για δοκιμή των scripts |
| `data/` | Τοπικός φάκελος για πραγματικά exports — **δεν ανεβαίνει ποτέ στο repo** (βλ. `.gitignore`) |

## Πώς να το χρησιμοποιήσετε στην πρώτη συνεδρία

Η δομή ακολουθεί το **Checklist πρώτης συνεδρίας Data Analytics** (Μέρος 2 του εγγράφου *Πρότυπο Διαδικασίας ITSM και Checklist Data Analytics*):

1. **Πριν τη συνεδρία** — Εκτυπώστε/ανοίξτε το `templates/first-session-notes.md` και συγκεντρώστε σε μία σελίδα τις ερωτήσεις της Ενότητας 2 του checklist (ανάγκες και προτεραιότητες, περιεχόμενο και ορισμοί, συχνότητα/κοινό/μορφή, δεδομένα/ποιότητα/πρόσβαση).
2. **Κατά τη συνεδρία** — Για κάθε αναφορά που αναφέρεται, συμπληρώστε ένα αντίγραφο του `templates/report-requirements.md` (όνομα, σκοπός/απόφαση, κοινό, εγκρίνων, πεδία/διαστάσεις/φίλτρα, ορισμοί, συχνότητα, μορφή, δείγμα, ανοικτές ερωτήσεις) και μία γραμμή στον πίνακα αναφορών (Ενότητα 3 του checklist).
3. **Μετά τη συνεδρία** — Καταγράψτε αποφάσεις και ανοικτά θέματα στο `templates/first-session-notes.md`, στείλτε τη σύνοψη στην ομάδα Teams την ίδια ημέρα και περάστε τα επόμενα βήματα ως subtasks στο ClickUp (χώρος *Fotakis projects*, λίστα *Q1 2027*, epic *Data Analytics*).
4. **Ανάλυση δειγμάτων** — Όταν παραλάβετε δείγματα αναφορών, αποθηκεύστε τα στον τοπικό φάκελο `data/` (όχι στο repo), τρέξτε το notebook `01-report-inventory.ipynb` για την απογραφή αναφορών και χρησιμοποιήστε τα `src/` modules για καθαρισμό, σύνοψη και γραφήματα. Για κάθε πεδίο, καταγράψτε τον ορισμό του στο `templates/data-dictionary.md`.

## Εγκατάσταση

```bash
# Δημιουργία και ενεργοποίηση εικονικού περιβάλλοντος
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Εγκατάσταση εξαρτήσεων
pip install -r requirements.txt
```

## Γρήγορη δοκιμή με τα συνθετικά δείγματα

```bash
# Από τη ρίζα του repo
python3 - <<'EOF'
import pandas as pd
from src.cleaning import clean_dataframe
from src.report_summary import summarise
from src.charts import bar_chart, monthly_trend

df = pd.read_csv("examples/sample-data.csv")
df = clean_dataframe(df)
print(summarise(df))
bar_chart(df, "category", "amount", "output/bar-category.png")
monthly_trend(df, "month", "amount", "output/trend-monthly.png")
EOF
```

Τα γραφήματα αποθηκεύονται στον φάκελο `output/` (δημιουργείται αυτόματα).

## Ασφάλεια

- **Ποτέ** μην ανεβάζετε (commit) διαπιστευτήρια, tokens, κωδικούς ή πραγματικές εξαγωγές δεδομένων.
- Πραγματικά αρχεία δεδομένων (`data/*.xlsx`, `data/*.csv`) εξαιρούνται από το version control μέσω του `.gitignore`.
- Τα αρχεία στον φάκελο `examples/` είναι συνθετικά και ασφαλή για κοινοποίηση.
- Πριν κοινοποιήσετε οποιοδήποτε αρχείο εκτός ομάδας έργου, ελέγξτε ότι δεν περιέχει πραγματικά εταιρικά δεδομένα.

## Έκδοση

- Έκδοση: 0.1 — αρχικό προσχέδιο (Δεκέμβριος 2026)
- Υπεύθυνος: Θοδωρής Φωτάκης — Technology Project Manager
- Έργο: Data Analytics, Q1 2027
