# AutoMailCAT – notes for Claude

Reguli generale (v1.1; textul complet: repo `dev-framework`, GLOBAL_RULES.md):
- Răspunde în română, scurt; rezultatul primul; spune ce nu ai putut verifica.
- Lucrează în etape mici: citește doar ce trebuie (caută, apoi deschide porțiunea), scrie doar funcțiile modificate, plan de 3–5 rânduri înainte de schimbări mari.
- După fiecare etapă rulează testele proiectului și notează în CHANGELOG.md.
- Parolele și cheile stau în keyring sau variabile de mediu; documentația vizibilă omite numele angajatorului, e-mailurile de firmă, ID-urile și numerele interne.
- Aplicații Windows: Python cu `pythonw`, tray, fără `.exe`; respectă DevPilot (`DEVPILOT_MANAGED`, `DEVPILOT_SUPPRESS`).
- Git: GitHub e sursa de adevăr; un singur laptop o dată; commit și push înainte de schimbarea laptopului; lasă Drive să termine sincronizarea.

- Python 3.10+, standard library only plus `pywin32` (Outlook COM) and optional `pystray` + `Pillow`. No `.exe` builds: the app is started from `start.bat` (antivirus blocks Python executables).
- Classic Outlook only. All COM calls stay on the `TeamWorker` thread (`amc/worker.py`).
- Decision logic lives in `amc/engine.py` and must stay free of Outlook/IO so it can be unit tested and used by the rule tester.
- UI: plain JavaScript in `web/` (no build step, no CDN). Every text goes through `web/js/i18n.js` in Romanian and English.
- README and docs: never mention the employer's name, company e-mail addresses, internal user IDs or internal numbers. Use `example.test` addresses in examples.
- Users are non-technical: settings are chosen in the interface (drop-downs, checkboxes), never by editing JSON.
- Code, comments and commit messages in English; replies to the user in Romanian.
- Tests: `python -m unittest discover -s tests -t .`; manual run without Outlook: `python automailcat.py --demo --no-tray`.

## Shared context
Project overview and open bugs/changes live in two Google Docs: **PROIECTE_CONTEXT (live)** and **MODIFICARI_PROIECTE (live)** — read only the AutoMailCAT section. Remove items from MODIFICARI once implemented and confirmed.

## Keep this file current
Update it in the same commit when: install/test/run commands change, a module is added/moved, the DevPilot integration changes, or a bug teaches a rule worth remembering. Not for ordinary features. Keep it under ~60 lines.
