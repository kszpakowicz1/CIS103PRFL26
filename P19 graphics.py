
from tkinter import*

def main():
    mainwin = Tk()
    wcan = Canvas(mainwin,bg='blue',width=600,height=600)
    wcan.pack()
    
    wcan.create_rectangle(230,600,300,450,fill='tan',width=3)
    wcan.create_oval(100,100,430,550,fill='tan',outline='black',width=3)
    wcan.create_rectangle(230,250,300,400,fill='tan',width=3)
    wcan.create_oval(70,370,101,250,fill='tan',width=3)
    wcan.create_oval(429,250,460,360,fill='tan',width=3)
    
    wcan.create_oval(310,260,400,300,fill='white',width=3) #right eye
    wcan.create_oval(350,290,380,260,fill='red',width=10)#right pupil
    
    wcan.create_oval(130,260,220,300,fill='white',width=3) #left eye
    wcan.create_oval(160,260,190,290,fill='red',width=10)#left pupil
    
    wcan.create_rectangle(188,437,350,470,fill='pink',width=2.5) #mouth

    wcan.create_rectangle(132,265,236,260,fill='black',width=3) #left eyebrow
    wcan.create_rectangle(295,265,400,260,fill='black',width=3) #right eytebrow

    wcan.create_rectangle(200,80,330,120,fill='brown',width=3)#hair
    
    mainwin.mainloop()
main()
