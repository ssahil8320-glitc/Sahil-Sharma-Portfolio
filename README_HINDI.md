# Sahil Sharma — Plush Theme Django Portfolio

## VS Code me run karne ke steps (Windows)

1. ZIP extract karke folder `Sahil_Plush_Portfolio` ko VS Code me open karein.
2. VS Code Terminal kholein (`Terminal > New Terminal`).
3. Virtual environment banayein:

```powershell
py -m venv venv
```

4. Activate karein:

```powershell
.\venv\Scripts\Activate.ps1
```

Agar execution policy error aaye to isi terminal me chalayein:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

5. Django install karein:

```powershell
python -m pip install -r requirements.txt
```

6. Database setup karein aur server start karein:

```powershell
python manage.py migrate
python manage.py runserver
```

7. Browser me `http://127.0.0.1:8000/` open karein.

## Pages
- `/` Home
- `/about/` About
- `/skills/` Skills
- `/projects/` Projects
- `/resume/` Resume
- `/contact/` Contact

## Apni details update karna
- Photo: `home/static/home/images/sahil-photo.webp` (aapki di hui photo yahan rakhi gayi hai).
- About text: `home/templates/home/about.html`
- Skills: `home/templates/home/skills.html`
- Projects: `home/templates/home/projects.html`
- Contact details: `home/templates/home/contact.html`
- Colors, layout aur animations: `home/static/home/css/style.css`

## Important
- Contact form abhi demo confirmation dikhata hai; email receive karne ke liye SMTP/email integration add karni hogi.
- Resume page par final PDF abhi add nahi hai. Apni final PDF ko `home/static/home/files/Sahil_Sharma_Resume.pdf` naam se rakhein aur `resume.html` me download link add karein.
- GitHub, LinkedIn aur YouTube footer links ko apne real profile URLs se replace karein.
- `settings.py` me deployment se pehle `SECRET_KEY`, `DEBUG` aur `ALLOWED_HOSTS` update karein.
