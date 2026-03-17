from tkinter import *
import datetime
window = Tk()
window.title("Calculator")
window.geometry("250x300")
user = int(input("When were you born? "))
answer = datetime.today() - user
print(" Your age is ",answer)