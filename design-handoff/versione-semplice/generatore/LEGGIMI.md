# Generatore dei disegni

Serve solo a chi disegna: non fa parte dell'app e non va messo in produzione.

- `build.py` crea le tavole del canvas da `lib.py` e `screens*.py`, le fotografa e controlla testi piccoli, contrasto e collegamenti.
- `copia.py` porta tavole e foto in `sorgenti/` e `schermate/`.
- `prove/` contiene le prove con tocchi veri usate nei controlli delle fasi (`act7.py` è la base, `t5.py` e `t6.py` le prove di Casa e meteo).

I percorsi negli script sono `/home/claude/work/v2`, `/home/claude/work/pw` e `/home/claude/work/handoff`: ricreare queste cartelle o cambiarli.
