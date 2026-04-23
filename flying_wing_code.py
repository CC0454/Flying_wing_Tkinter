"""This code is made to assist in the design and creation of FPV flying wings."""
from tkinter import *
from tkinter import messagebox
import math

class wing_support:
    pass

class ui_main:
    def __init__(self, parent):
        """This is the main defining def segment of the class UI_main. It is used to define all of the tk UI for all three tabs"""

        # region This reigon contains the frame for the tab bar and the code for the tab's HCL
        self.tab_bar = Frame(parent)
        self.tab_bar.pack()

        self.tab_varible = IntVar(value= 1)
        
        add_tab_button = Radiobutton(self.tab_bar, text= "Add", indicatoron = False, variable= self.tab_varible, value= 1)
        veiw_tab_button = Radiobutton(self.tab_bar, text= "Veiw", indicatoron = False, variable= self.tab_varible, value= 2)
        edit_tab_button = Radiobutton(self.tab_bar, text = "Edit", indicatoron = False, variable= self.tab_varible, value= 3)


        add_tab_button.grid(column= 0, row = 0)
        veiw_tab_button.grid(column= 1, row = 0)
        edit_tab_button.grid(column= 2, row = 0)

        # endregion


if __name__ == "__main__":
    root = Tk()
    new_class = ui_main(root)
    root.mainloop()

