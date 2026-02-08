# Bürgergeld-Aimtraining

import tkinter as tk
import time
import random


SPIELDAUER = 30 
# Trefferzähler 
treffer = 0

#Fenster festlegen
fenster = tk.Tk()
fenster.config(bg='lightblue')
fenster.title('Bürgergeld Aimtraining')
fenster.geometry("1600x800")

# Zeitvariablen
spielzeit = tk.StringVar(value=f"Zeit: {SPIELDAUER:.2f}")
startzeit = None
timer_läuft = False

# Timer und Treffer aktualisieren
def timer_update():
    global treffer
    if not timer_läuft:
        return

    verbleibend = SPIELDAUER - (time.time() - startzeit)

    if verbleibend <= 0:
        spielzeit.set("Zeit: 0.00")
        spiel_beenden()
        return

    spielzeit.set(f"Zeit: {verbleibend:.2f}")
    treffer_label.config(text=f"Treffer: {treffer}")
    treffer_label.place(x=770, y=700)
    fenster.after(50, timer_update)

# Funktionen zur Starttaste
def starten():
    global startzeit, timer_läuft, treffer
    treffer = 0
    startzeit = time.time()
    timer_läuft = True

    starttext.pack_forget()
    start.pack_forget()

    spieldauer.pack(pady=10)
    ziel.place(x=800, y=400)

    timer_update()


# Funktionen zum Beenden des Spiels
def spiel_beenden():
    global timer_läuft
    timer_läuft = False
    ziel.place_forget()

    gameover.config(text="Zeit abgelaufen!", fg="red")
    gameover.pack(pady=20)
    start.config(text="Nochmal spielen", command=starten)
    start.pack(pady=30)


# Bei Treffer
def ziel_getroffen():
    global treffer
    if not timer_läuft:
        return

    ziel.place_forget()
    ziel.place(x=random.randint(50, 1550), y=random.randint(50, 750))
    
    treffer += 1
    

# Wifgets >> UI
starttext = tk.Label(
    fenster,
    text='Willkommen zum Bürgergeld Aimtraining\nDrücke Start um zu beginnen',
    font=('Arial', 24)
)
starttext.pack(pady=200)

start = tk.Button(
    fenster,
    text='Start',
    font=('Arial', 18),
    command=starten
)
start.pack()

spieldauer = tk.Label(
    fenster,
    textvariable=spielzeit,
    font=('Arial', 18)
)

ziel = tk.Button(
    fenster,
    text="🎯",
    font=('Arial', 24),
    command=ziel_getroffen
)

gameover = tk.Label(
    fenster,
    font=('Arial', 24)
)
# Zeigt die Anzahl der Treffer an
treffer_label = tk.Label(
    fenster,
    text="Treffer: 0",
    font=('Arial', 18)
)

fenster.mainloop()