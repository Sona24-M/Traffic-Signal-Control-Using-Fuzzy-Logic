# Traffic Signal Control Using Fuzzy Logic — Web Version

A Flask web interface for the uploaded Python traffic-signal fuzzy-logic project.

## Run locally

1. Install Python 3.9 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment (optional but recommended):

   Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the website:
   ```bash
   python app.py
   ```

6. Open the local address shown in the terminal, normally http://127.0.0.1:5000

## Project files

- `app.py` — Flask routes and form handling.
- `fuzzy_engine.py` — traffic fuzzy sets, rule table and inference calculation.
- `templates/index.html` — website interface.
- `static/style.css` — page styling.

## Important implementation note

The uploaded original Python file contains an incomplete `main()` inference aggregation section (including references to undefined variables and a result dictionary that is never populated). This web version keeps the original traffic labels, rule combinations and duration categories, and provides a working max-min fuzzy-rule evaluation in the web interface. It is therefore a repaired web adaptation, not a line-for-line execution of the original script.

The original `secs()` function's fallback returns 45 seconds for non-long categories, while long returns 150 seconds. This timing convention is reflected in the web adapter. The interface is a simulation/demo and does not control real traffic signals.
