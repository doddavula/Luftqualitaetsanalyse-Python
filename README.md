
# Luftqualitätsanalyse – Python & interaktives Dashboard

## Projektbeschreibung

In diesem Projekt analysiere ich historische Luftqualitätsdaten aus Deutschland mithilfe von Python und der OpenAQ-API.

Ziel des Projekts ist es, Luftschadstoffdaten abzurufen, aufzubereiten, zu analysieren und mithilfe eines interaktiven Dashboards zu visualisieren.

## 🌐 Live-Dashboard

**Entdecken Sie mein interaktives Luftqualitäts-Dashboard:**

👉 [Live-Dashboard öffnen](https://luftqualitaetsanalyse-python.onrender.com)

Das Dashboard ermöglicht die interaktive Analyse und Visualisierung von Luftqualitätsdaten.

**Funktionen:**

- Überwachung von Schadstoffmesswerten (z. B. CO und SO₂)
- Vergleich verschiedener Messstandorte
- Analyse von Messwerten über unterschiedliche Zeiträume
- Interaktive Diagramme und Kennzahlen (KPIs)

## Verwendete Technologien

- Python
- Pandas
- Requests
- REST-API (OpenAQ)
- JSON
- Plotly
- Dash

## Projektablauf

1. Abruf von Luftqualitätsdaten über die OpenAQ-API.
2. Erfassung von Messstationen, Sensoren und Messwerten.
3. Datenbereinigung und Datenvalidierung mit Pandas.
4. Explorative Datenanalyse (EDA).
5. Erstellung von Datenvisualisierungen mit Plotly.
6. Entwicklung eines interaktiven Web-Dashboards mit Dash.

## Analysierte Luftschadstoffe

- CO – Kohlenmonoxid
- NO – Stickstoffmonoxid
- NO₂ – Stickstoffdioxid
- O₃ – Ozon
- PM2.5 – Feinstaub (Partikel kleiner als 2,5 µm)
- PM10 – Feinstaub (Partikel kleiner als 10 µm)
- SO₂ – Schwefeldioxid

## Funktionen des Dashboards

- Filterung nach Messstation
- Filterung nach Luftschadstoff
- Auswahl verfügbarer Messzeiträume
- KPI-Kennzahlen:
  - Anzahl der Messungen
  - Durchschnittlicher Messwert
  - Anzahl der Messstandorte
- Visualisierung der Schadstoffentwicklung im Zeitverlauf
- Vergleich der durchschnittlichen Messwerte verschiedener Schadstoffe

## Screenshots

### Dashboard-Übersicht

![Dashboard-Übersicht](screenshots/dashboard-overview.png)

### Schadstoffvergleich

![Schadstoffvergleich](screenshots/pollutant-comparison.png)

## Zentrale Analyseergebnisse

- Insgesamt wurden 390 Messdatensätze analysiert.
- Die Analyse umfasst sieben verschiedene Luftschadstoffe.
- Die historischen Messdaten reichen von 2016 bis 2023.
- Die aufgezeichneten Konzentrationen unterscheiden sich je nach Schadstoff.
- Das Dashboard ermöglicht die interaktive Auswertung nach Messstation, Schadstoff und Zeitraum.

## Projekt lokal ausführen

1. Repository herunterladen oder klonen.
2. Eine virtuelle Python-Umgebung erstellen und aktivieren.
3. Benötigte Bibliotheken installieren:

```bash
pip install -r requirements.txt
```

4. Für die erneute Datenabfrage über die API einen API-Schlüssel in einer `.env`-Datei hinterlegen.

5. Dashboard starten:

```bash
python dashboard/app.py
```

6. Im Browser öffnen:

```text
http://127.0.0.1:8050
```

## Datenquelle

[OpenAQ](https://openaq.org/)

Für dieses Projekt werden historische Luftqualitätsmessdaten verwendet.

## Autorin

Anitha Doddavula