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
        
        add_tab_button = Radiobutton(self.tab_bar, text= "Add", indicatoron = False, variable= self.tab_varible, value= 1, command= lambda: self.tab_change(1))
        veiw_tab_button = Radiobutton(self.tab_bar, text= "Veiw", indicatoron = False, variable= self.tab_varible, value= 2, command= lambda: self.tab_change(2))
        edit_tab_button = Radiobutton(self.tab_bar, text = "Edit", indicatoron = False, variable= self.tab_varible, value= 3, command= lambda: self.tab_change(3))


        add_tab_button.grid(column= 0, row = 0)
        veiw_tab_button.grid(column= 1, row = 0)
        edit_tab_button.grid(column= 2, row = 0)

        # endregion

        # region This reigon contains the code for the entry tab

        # Frame creation
        self.entry_tab_frame = Frame(parent)
        self.entry_tab_frame.pack()

        entry_tab_name_frame = Frame(self.entry_tab_frame)
        entry_tab_name_frame.pack()

        entry_tab_general_frame = Frame(self.entry_tab_frame)
        entry_tab_general_frame.pack()

        entry_tab_comments_frame = Frame(self.entry_tab_frame)
        entry_tab_comments_frame.pack()

        # Name varible creation and name entry
        self.name_varible = StringVar()
        name_entry_label = Label(entry_tab_name_frame, text= "Name:")
        name_entry = Entry(entry_tab_name_frame, textvariable= self.name_varible)
        
        name_entry_label.grid(row = 0, column= 0, padx = 10, pady= 20)
        name_entry.grid(row = 0, column= 1, padx = (0, 10))

        # region This subreigon contains all of the general entries

        #Creation of all important Varibles
        self.auw_varible = IntVar(value= "")
        self.CoG_varible = IntVar(value= "")
        self.root_varible = IntVar(value= "")
        self.tip_varible = IntVar(value= "")
        self.span_varible = IntVar(value= "")
        self.wash_varible = IntVar(value= "")
        self.sweep_varible = IntVar(value= "")
        self.dithe_varible = IntVar(value= "")

        # Line 1
        auw_entry_label = Label(entry_tab_general_frame, text= "AUW:")
        auw_entry = Entry(entry_tab_general_frame, textvariable= self.auw_varible, width= 5)

        auw_entry_label.grid(row = 0, column= 0, pady= (0, 20), padx = (10, 5))
        auw_entry.grid(row = 0, column= 1, pady= (0, 20), padx = (0, 10))


        CoG_entry_label = Label(entry_tab_general_frame, text= "CoG %:")
        CoG_entry = Entry(entry_tab_general_frame, textvariable= self.CoG_varible, width= 5)

        CoG_entry_label.grid(row = 0, column = 2, pady= (0, 20), padx = (0, 5))
        CoG_entry.grid(row = 0, column= 3, pady= (0, 20), padx = (0, 10))

        # Line 2
        root_entry_label = Label(entry_tab_general_frame, text= "Root:")
        root_entry = Entry(entry_tab_general_frame, textvariable= self.root_varible, width = 5)

        root_entry_label.grid(row = 1, column= 0, pady= (0, 20), padx = (10, 5))
        root_entry.grid(row = 1, column= 1, pady= (0, 20), padx = (0, 10))


        tip_entry_label = Label(entry_tab_general_frame, text= "Tip:")
        tip_entry = Entry(entry_tab_general_frame, textvariable= self.tip_varible, width= 5)

        tip_entry_label.grid(row = 1, column = 2, pady= (0, 20), padx = (0, 5))
        tip_entry.grid(row = 1, column= 3, pady= (0, 20), padx = (0, 10))

        # Line 3 
        span_entry_label = Label(entry_tab_general_frame, text= "Span:")
        span_entry = Entry(entry_tab_general_frame, textvariable= self.span_varible, width= 5)

        span_entry_label.grid(row = 2, column= 0, pady= (0, 20), padx = (10, 5))
        span_entry.grid(row = 2, column= 1, pady= (0, 20), padx = (0, 10))

        wash_entry_label = Label(entry_tab_general_frame, text= "Washout:")
        wash_entry = Entry(entry_tab_general_frame, textvariable= self.wash_varible, width= 5)

        wash_entry_label.grid(row = 2, column = 2, pady= (0, 20), padx = (0, 5))
        wash_entry.grid(row = 2, column= 3, pady= (0, 20), padx = (0, 10))

        #line 4
        sweep_entry_label = Label(entry_tab_general_frame, text= "Sweep (deg):")
        sweep_entry = Entry(entry_tab_general_frame, textvariable= self.sweep_varible, width = 5)

        sweep_entry_label.grid(row = 3, column= 0, pady= (0, 20), padx = (10, 5))
        sweep_entry.grid(row = 3, column= 1, pady= (0, 20), padx = (0, 10))

        dithe_entry_label = Label(entry_tab_general_frame, text= "Dithe:")
        dithe_entry = Entry(entry_tab_general_frame, textvariable= self.dithe_varible, width = 5)

        dithe_entry_label.grid(row = 3, column = 2, pady= (0, 20), padx = (0, 5))
        dithe_entry.grid(row = 3, column= 3, pady= (0, 20), padx = (0, 10))

        # endregion

        # Code for final comments and submit button
        comments_varible = StringVar()

        comments_entry_label = Label(entry_tab_comments_frame, text= "Comments:")
        comments_entry = Entry(entry_tab_comments_frame, textvariable= comments_varible, width = 30)

        comments_entry_label.pack()
        comments_entry.pack(ipady= 3)

        submit_button = Button(entry_tab_comments_frame, text="Submit", height= 2, width= 20)
        
        submit_button.pack(pady= 10)

        # endregion

        # region This reigon contains the code for the veiw tab

        self.veiw_tab_frame = Frame(parent)

        self.veiw_name_frame = Frame(self.veiw_tab_frame)
        self.veiw_name_frame.pack()

        self.veiw_general_frame = Frame(self.veiw_tab_frame)
        self.veiw_general_frame.pack()

        self.veiw_comments_frame = Frame(self.veiw_tab_frame)
        self.veiw_comments_frame.pack()


        # Name label
        name_veiw = Label(self.veiw_name_frame, text= "Black Milk 13")
        name_veiw.pack(padx = 10, pady= 20)
        
        # General Labels, row 1
        self.wcl_veiw_intro = Label(self.veiw_general_frame, text= "WCL:")
        self.wcl_veiw = Label(self.veiw_general_frame, text= "13")

        self.wcl_veiw_intro.grid(row = 0, column= 0, pady= (0, 20), padx = (10, 5))
        self.wcl_veiw.grid(row = 0, column= 1, pady= (0, 20), padx = (0, 10))


        self.auw_veiw_intro = Label(self.veiw_general_frame, text= "AUW:")
        self.auw_veiw = Label(self.veiw_general_frame, text= "400" + "g")

        self.auw_veiw_intro.grid(row = 0, column = 2, pady= (0, 20), padx = (0, 5))
        self.auw_veiw.grid(row = 0, column= 3, pady= (0, 20), padx = (0, 10))


        # Row 2
        self.root_veiw_intro = Label(self.veiw_general_frame, text= "Root:")
        self.root_veiw = Label(self.veiw_general_frame, text= "250" + "mm")

        self.root_veiw_intro.grid(row = 1, column= 0, pady= (0, 20), padx = (10, 5))
        self.root_veiw.grid(row = 1, column= 1, pady= (0, 20), padx = (0, 10))

        
        self.tip_veiw_intro = Label(self.veiw_general_frame, text= "Tip:")
        self.tip_veiw = Label(self.veiw_general_frame, text= "120" + "mm")

        self.tip_veiw_intro.grid(row = 1, column = 2, pady= (0, 20), padx = (0, 5))
        self.tip_veiw.grid(row = 1, column= 3, pady= (0, 20), padx = (0, 10))


        # Row 3
        self.sweepA_veiw_intro = Label(self.veiw_general_frame, text= "Sweep θ:")
        self.sweepA_veiw = Label(self.veiw_general_frame, text= "25" + "deg")

        self.sweepA_veiw_intro.grid(row = 2, column= 0, pady= (0, 20), padx = (10, 5))
        self.sweepA_veiw.grid(row = 2, column= 1, pady= (0, 20), padx = (0, 10))

        self.sweep_veiw_intro = Label(self.veiw_general_frame, text= "Sweep:")
        self.sweep_veiw = Label(self.veiw_general_frame, text= "25" + "deg")

        self.sweep_veiw_intro.grid(row = 2, column = 2, pady= (0, 20), padx = (0, 5))
        self.sweep_veiw.grid(row = 2, column= 3, pady= (0, 20), padx = (0, 10))



        # row 4 
        self.aspect_veiw_intro = Label(self.veiw_general_frame, text= "aspect:")
        self.aspect_veiw = Label(self.veiw_general_frame, text= "4")

        self.aspect_veiw_intro.grid(row = 3, column= 0, pady= (0, 20), padx = (10, 5))
        self.aspect_veiw.grid(row = 3, column= 1, pady= (0, 20), padx = (0, 10))

        self.dithe_veiw_intro = Label(self.veiw_general_frame, text= "Dithe")
        self.dithe_veiw = Label(self.veiw_general_frame, text= "2" + "deg")

        self.dithe_veiw_intro.grid(row = 3, column = 2, pady= (0, 20), padx = (0, 5))
        self.dithe_veiw.grid(row = 3, column= 3, pady= (0, 20), padx = (0, 10))


        # row 5
        self.cogm_veiw_intro = Label(self.veiw_general_frame, text= "Cog %:")
        self.cogm_veiw = Label(self.veiw_general_frame, text= "20" + "%")

        self.cogm_veiw_intro.grid(row = 4, column= 0, pady= (0, 20), padx = (10, 5))
        self.cogm_veiw.grid(row = 4, column= 1, pady= (0, 20), padx = (0, 10))

        self.cogd_veiw_intro = Label(self.veiw_general_frame, text= "CoG Dist:")
        self.cogd_veiw = Label(self.veiw_general_frame, text= "40" + "mm")

        self.cogd_veiw_intro.grid(row = 4, column = 2, pady= (0, 20), padx = (0, 5))
        self.cogd_veiw.grid(row = 4, column= 3, pady= (0, 20), padx = (0, 10))


        #row 6
        self.cogm_veiw_intro = Label(self.veiw_general_frame, text= "Cog %:")
        self.cogm_veiw = Label(self.veiw_general_frame, text= "20" + "%")

        self.cogm_veiw_intro.grid(row = 5, column= 0, pady= (0, 20), padx = (10, 5))
        self.cogm_veiw.grid(row = 5, column= 1, pady= (0, 20), padx = (0, 10))

        self.cogd_veiw_intro = Label(self.veiw_general_frame, text= "CoG Dist:")
        self.cogd_veiw = Label(self.veiw_general_frame, text= "40" + "mm")

        self.cogd_veiw_intro.grid(row = 5, column = 2, pady= (0, 20), padx = (0, 5))
        self.cogd_veiw.grid(row = 5, column= 3, pady= (0, 20), padx = (0, 10))


        # Comments

        self.veiw_comments_label = Label(self.veiw_comments_frame, text= "Extra Comments:")
        self.veiw_comments = Label(self.veiw_comments_frame, text= "loreum ipsum")

        self.veiw_comments_label.pack(pady=20, padx= 10)
        self.veiw_comments.pack(pady= 10)

        self.edit_tab_frame = Frame(parent)

        edit_tab_test_label = Label(self.edit_tab_frame, text="edit tab")
        edit_tab_test_label.pack()

    # endregion




    def tab_change(self, tab):
        """This method changes the tabs on button press, It does this by packing and unpacking tab - corrosponding frames"""

        if tab == 1:
            self.entry_tab_frame.pack()
            self.veiw_tab_frame.pack_forget()
            self.edit_tab_frame.pack_forget()
        elif tab == 2:
            self.entry_tab_frame.pack_forget()
            self.veiw_tab_frame.pack()
            self.edit_tab_frame.pack_forget()
        elif tab == 3:
            self.entry_tab_frame.pack_forget()
            self.veiw_tab_frame.pack_forget()
            self.edit_tab_frame.pack()




if __name__ == "__main__":
    root = Tk()
    new_class = ui_main(root)
    root.mainloop()

