# energy = 100 
# age = 10
# print (energy)
# print (age)
# Task completed on 31 December 10:30 PM 2026 ; > 

class organism:
    def __init__(self, energy, age):
     self.energy = energy
     self.age = age 

    def push_up(self):
       self.energy = self.energy - 10

Ethan = organism(10000,18)
print("Ethan's energy:", Ethan.energy )
print("Ethan's age:", Ethan.age )

import tkinter as tk 
def detect_push_up(event):
   Ethan.push_up()
   energy_label.config(text=Ethan.energy)
   print ("push-up detected!")
   print ("remaining energy:", Ethan.energy)

window = tk.Tk()
window.title("Artificial Biosystem")
energy_label = tk.Label(window, text=Ethan.energy, font=("Aptos", 50))
energy_label.pack()
window.bind("<Down>", detect_push_up)
window.mainloop()

#Organism class added
#Ethan is an Organism
# each time Down key is press a push up event occurs
#Each push-up reduces 10 energy from Ethan the oreo oops i mean organism ; P 