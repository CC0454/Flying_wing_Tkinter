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

        

        entry_name_list = [["Name", StringVar(value= "")],["AUW", 0, 1, 10000],["CoG %", 0, 0, 100],["Root", 0, 10, 10000],["Tip", 0, 10, 10000],["Span", 0, 10, 10000],["Wash", 0, 0, 15],["Sweep", 0, 0, 90],["Dithe", 0, 0, 15],["Comments", StringVar(value= "")]]
        
        for indiviual in entry_name_list[1:-1]:
            indiviual[1] = (StringVar(value= ""))
        
        Label(entry_tab_name_frame, text= entry_name_list[0][0]).grid(row = 0, column= 0, padx = 10, pady= 20)
        Entry(entry_tab_name_frame, textvariable= entry_name_list[0][1]).grid(row = 0, column= 1, padx = (0, 10))

        variable1 = ""
        variable2 = ""  

        for loops, line in enumerate(entry_name_list[1:-1]):
            if variable1 == "":
                variable1 = line
                continue
            elif variable2 == "":
                variable2 = line

                Label(entry_tab_general_frame, text= variable1[0]).grid(row = int((loops+1)/2), column= 0, pady= (0, 20), padx = (10, 5))
                Entry(entry_tab_general_frame, textvariable= variable1[1], width= 5).grid(row = int((loops+1)/2), column= 1, pady= (0, 20), padx = (0, 10))

                Label(entry_tab_general_frame, text= variable2[0]).grid(row = int((loops+1)/2), column = 2, pady= (0, 20), padx = (0, 5))
                Entry(entry_tab_general_frame, textvariable= variable2[1], width= 5).grid(row = int((loops+1)/2), column= 3, pady= (0, 20), padx = (0, 10))
                                                                        
                variable1 = ""
                variable2 = ""

        Label(entry_tab_comments_frame, text= entry_name_list[-1][0]).pack()
        Entry(entry_tab_comments_frame, textvariable= entry_name_list[-1][1], width = 30).pack(ipady= 3)

        
        submit_button = Button(entry_tab_comments_frame, text="Submit", height= 2, width= 20, command=lambda: self.input_validation(entry_name_list))
        submit_button.pack(pady= 10)

        # endregion
    
        # region This region contains the code for the veiw tab

        self.veiw_tab_frame = Frame(parent)

        self.veiw_name_frame = Frame(self.veiw_tab_frame)
        self.veiw_name_frame.pack()

        self.veiw_general_frame = Frame(self.veiw_tab_frame)
        self.veiw_general_frame.pack()

        self.veiw_comments_frame = Frame(self.veiw_tab_frame)
        self.veiw_comments_frame.pack()



        veiw_name_list = [["Name", StringVar(value= "Generic name")],["WCL"],["AUW"],["CoG %"],["Cog D"],["Root"],["Tip"],["Span"],["Wash"],["Sweep A"],["Sweep D"],["Aspect"],["Dithe"],["Comments", StringVar(value= "Loreum ipsum")]]
        
        for indiviual in veiw_name_list[1:-1]:
            indiviual.append(IntVar(value= 0))
        
        Label(self.veiw_name_frame, text= veiw_name_list[0][0]).grid(row = 0, column= 0, padx = 10, pady= 20)
        Label(self.veiw_name_frame, text= veiw_name_list[0][1].get()).grid(row = 0, column= 1, padx = (0, 10))

        variable1 = ""
        variable2 = ""  

        for loops, line in enumerate(veiw_name_list[1:-1]):
            if variable1 == "":
                variable1 = line
                continue
            elif variable2 == "":
                variable2 = line

                Label(self.veiw_general_frame, text= variable1[0] + ":").grid(row = int((loops+1)/2), column= 0, pady= (0, 20), padx = (10, 5))
                Label(self.veiw_general_frame, text= variable1[1].get(), width= 5).grid(row = int((loops+1)/2), column= 1, pady= (0, 20), padx = (0, 10))

                Label(self.veiw_general_frame, text= variable2[0] + ":").grid(row = int((loops+1)/2), column = 2, pady= (0, 20), padx = (0, 5))
                Label(self.veiw_general_frame, text= variable2[1].get(), width= 5).grid(row = int((loops+1)/2), column= 3, pady= (0, 20), padx = (0, 10))
                                                                        
                variable1 = ""
                variable2 = ""

        Label(self.veiw_comments_frame, text= veiw_name_list[-1][0]).pack()
        Label(self.veiw_comments_frame, text= veiw_name_list[-1][1].get(), width = 30).pack(ipady= 3)
        # endregion

        # region This region contains the code for the edit tab

        self.edit_tab_frame = Frame(parent)

        edit_tab_name_frame = Frame(self.edit_tab_frame)
        edit_tab_name_frame.pack()

        edit_tab_general_frame = Frame(self.edit_tab_frame)
        edit_tab_general_frame.pack()

        edit_tab_comments_frame = Frame(self.edit_tab_frame)
        edit_tab_comments_frame.pack()

        edit_name_list = [["Name", StringVar()],["AUW", 0, 1, 10000],["CoG %", 0, 0, 100],["Root", 0, 10, 10000],["Tip", 0, 10, 10000],["Span", 0, 10, 10000],["Wash", 0, 0, 15],["Sweep", 0, 90],["Dithe", 0, 0, 15],["Comments", StringVar()]]
        
        for indiviual in edit_name_list[1:-1]:
            indiviual.append(StringVar(value= "0"))
        
        Label(edit_tab_name_frame, text= edit_name_list[0][0]).grid(row = 0, column= 0, padx = 10, pady= 20)
        Entry(edit_tab_name_frame, textvariable= edit_name_list[0][1]).grid(row = 0, column= 1, padx = (0, 10))

        variable1 = ""
        variable2 = ""  

        for loops, line in enumerate(edit_name_list[1:-1]):
            if variable1 == "":
                variable1 = line
                continue
            elif variable2 == "":
                variable2 = line

                Label(edit_tab_general_frame, text= variable1[0]).grid(row = int((loops+1)/2), column= 0, pady= (0, 20), padx = (10, 5))
                Entry(edit_tab_general_frame, textvariable= variable1[1], width= 5).grid(row = int((loops+1)/2), column= 1, pady= (0, 20), padx = (0, 10))

                Label(edit_tab_general_frame, text= variable2[0]).grid(row = int((loops+1)/2), column = 2, pady= (0, 20), padx = (0, 5))
                Entry(edit_tab_general_frame, textvariable= variable2[1], width= 5).grid(row = int((loops+1)/2), column= 3, pady= (0, 20), padx = (0, 10))
                                                                        
                variable1 = ""
                variable2 = ""

        Label(edit_tab_comments_frame, text= edit_name_list[-1][0]).pack()
        Entry(edit_tab_comments_frame, textvariable= edit_name_list[-1][1], width = 30).pack(ipady= 3)

        submit_button = Button(edit_tab_comments_frame, text="Submit", height= 2, width= 15)
        prev_button = Button(edit_tab_comments_frame, text= "Prev", height= 2, width= 5)
        next_button = Button(edit_tab_comments_frame, text= "Next", height= 2, width= 5)

        prev_button.pack(side = "left")
        submit_button.pack(side="left", pady= 10)
        next_button.pack(side = "right")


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

            """
            self.name_veiw.config(text= self.name_varible.get())
            self.auw_veiw.config(text= self.auw_varible.get())
            self.root_veiw.config(text= self.root_varible.get())
            self.tip_veiw.config(text= self.tip_varible.get())
            self.sweepA_veiw.config(text= self.sweep_varible.get())
            self.dithe_veiw.config(text= self.dithe_varible.get())
            self.cogm_veiw.config(text= self.CoG_varible.get())
            self.span_veiw.config(text= self.span_varible.get())
            self.wash_veiw.config(text= self.wash_varible.get())
            """

        elif tab == 3:
            self.entry_tab_frame.pack_forget()
            self.veiw_tab_frame.pack_forget()
            self.edit_tab_frame.pack()

    def input_validation(self, given_list):
        error_list = [] 

        if given_list[0][1].get() == "" and given_list[-1][1].get() == "":
            messagebox.showerror(title= "Missing alot", message= "Give your plane a name and a description")

        elif given_list[0][1].get() == "":
            messagebox.showerror(title= "No name", message= "Give your plane a name")
        
        elif given_list[-1][1].get() == "":
            messagebox.showerror(title= "No description", message= "Give your plane a description")

            

        for indavidual_contstriant in given_list[1:-1]:

            if indavidual_contstriant[1].get() == "":
                error_list.append(f"{indavidual_contstriant[0]} is empty")
                continue
            
            try:
                print(int(indavidual_contstriant[1].get()))
            except:
                error_list.append(f"{indavidual_contstriant[0]} is not a valid interger")
                continue


            if int(indavidual_contstriant[1].get()) not in range(indavidual_contstriant[2], indavidual_contstriant[3]):
                error_list.append(f"{indavidual_contstriant[0]} is out of the range {indavidual_contstriant[2]} - {indavidual_contstriant[3]}")

            

        print(error_list)


if __name__ == "__main__":
    root = Tk()
    new_class = ui_main(root)
    root.mainloop()
