# Teste manuale

## 0.2.0

Actualizare înainte de test: închide AutoMailCAT din tray → `git pull` (sau descarcă din nou ZIP-ul) → `start.bat`. Dependențele nu s-au schimbat, deci nu trebuie `install.bat`. În browser, Ctrl+F5 o dată.

1. `start-demo.bat` → se deschide interfața cu meniul în stânga.
2. Ziua de azi: marchează un agent *Absent* → Confirmă ziua → apare „Confirmat de …”.
3. Demo → adaugă mailurile de probă → în Ziua de azi cresc „mailuri alocate” și numărul fiecărui agent (în cel mult 10 secunde).
4. Jurnal: caută „factura” → rămân doar mailurile respective; clic pe un rând → explicația.
5. Butonul de temă: Automat → Luminos → Întunecat; după reîncărcare rămâne ales.
6. Îngustează fereastra: meniul trece sus, nimic nu iese din ecran.
7. Cu Outlook real: un mail nou primește categoria ca înainte; un reply rămâne la același agent.
