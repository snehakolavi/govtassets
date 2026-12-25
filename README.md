# School Asset Portal — Role Access (Flask Project)

Exact Flask conversion of `School_Role_Login_Slider_Preview (1).html` with the embedded hero image extracted to `static/images/hero.png`, styles in `static/css/style.css`, slider logic in `static/js/app.js`, and role-based session login wired in `app.py`.

## Project Structure

```text
school-asset-portal/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   └── dashboard.html
└── static/
    ├── css/
    │   └── style.css
    ├── js/
    │   └── app.js
    └── images/
        └── hero.png
```

## Setup & Run

```powershell
cd "C:\Users\my pc\.gemini\antigravity\scratch\school-asset-portal"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

When you run `python app.py`, it prints the direct URL:

```text
========================================================
  School Asset Portal — Role Access
  Open URL: http://127.0.0.1:5000
========================================================
```

Open `http://127.0.0.1:5000` in your browser.

## Demo Role Credentials

| Role | Username | Password |
| :--- | :--- | :--- |
| State Admin | `stateadmin` | `admin123` |
| District Officer | `district` | `district123` |
| Headmaster | `headmaster` | `head123` |
| Teacher | `teacher` | `teacher123` |
| Maintenance Staff | `staff` | `staff123` |

## Environment Variables (Optional)

- `SECRET_KEY`: Fixed Flask session secret (defaults to a random key generated at startup).
- `HOST`: Bind host (default `127.0.0.1`).
- `PORT`: Server port (default `5000`).
