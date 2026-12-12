from tkinter import *
from datetime import *

def Labels(winmain):
    title = Label(winmain, text='Temperature Conversion',
                  font = ('Arial Bold', 18))
    title.place(x=95,y=35)

    kel = Label(winmain, text='Kelvin: ',
                  font = ('Arial', 15))
    kel.place(x=70,y=150)

    cel = Label(winmain, text='Celsius: ',
                  font = ('Arial', 15))
    cel.place(x=70,y=220)

    far = Label(winmain, text='Fahrenheit: ',
                  font = ('Arial', 15))
    far.place(x=70,y=290)
    return()


def Textbox(winmain):
    txtkel = Entry(winmain, width=12, font=('Arial', 15))
    txtkel.place(x=280,y=150)

    txtcel = Entry(winmain, width=12, font=('Arial', 15))
    txtcel.place(x=280,y=220)

    txtfar = Entry(winmain, width=12, font=('Arial', 15))
    txtfar.place(x=280,y=290)

    txterror = Entry(winmain, width=28, font=('Arial', 18),
                     fg = 'red')
    txterror.place(x=58,y=350)
    return(txtkel, txtcel, txtfar, txterror)


def Buttons(winmain,txtkel, txtcel, txtfar, txterror):
    
    calc = Button(winmain, text='CALC', font = ('Arial Bold', 18),
                  command=lambda: EventCalc(txtkel, txtcel, txtfar, txterror))
    calc.pack()
    calc.place(x=100,y=430)

    clear = Button(winmain, font = ('Arial Bold', 18),
                   text='CLEAR',
                   command=lambda: EventClear(txtkel, txtcel, txtfar, txterror))
    clear.pack()
    clear.place(x=280,y=430)
    
    return()


def EventCalc(txtkel, txtcel, txtfar, txterror):

    #Clear Results
    txtcel.delete(0, END)
    txtfar.delete(0, END)
    txterror.delete(0, END)

    #Check if blank
    if txtkel.get() == '':
        txterror.insert(0, 'error - Enter a value for Kelvin')
        return

    try:
        inpkel = float(txtkel.get())

    except ValueError, TypeError:
        txterror.insert(0, 'error - Input must be a number')
        return

    if inpkel <= 0:
        txterror.insert(0, 'error - Kelvin must be above zero')
    
    
    #Formula(Kelvin to Celsius)
    inpcel = inpkel - 273.15
    #Formula(Kelvin to Fahrenheit)
    inpfar = (9/5) * (inpkel - 273) + 32

    #Results
    txtcel.insert(0, (inpcel, 2))
    txtfar.insert(0, (inpfar, 2))
    return()

def EventClear(txtkel, txtcel, txtfar, txterror):
    txtkel.delete(0, END)
    txtcel.delete(0, END)
    txtfar.delete(0, END)
    txterror.delete(0, END)
    return()

#---------------------------------

def main():
    print('-->start<--')
    
#Main Window:
    winmain = Tk()
    winmain.geometry('500x520')
    winmain.title('P18')
    winmain.configure(bg='turquoise')
    winmain.resizable(FALSE,FALSE)

    Labels(winmain)
    txtkel, txtcel, txtfar, txterror = Textbox(winmain)
    Buttons(winmain,txtkel, txtcel, txtfar, txterror)
    
    winmain.mainloop()
    return()

#---------------------------------
def P18():
    ans = 'y'
    while (ans.upper() == 'Y'):
        print('\n')
        main()
        print('\n')
        ans = input('Run Again y = yes n = no: ')
    return

print('Program P18 started at: ',
      datetime.now())
P18()
print('Program P18 ended at: ',
      datetime.now())

