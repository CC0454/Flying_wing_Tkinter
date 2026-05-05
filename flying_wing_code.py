"""This code is made to assist in the design and creation of FPV flying wings."""
from tkinter import *
from tkinter import messagebox
from math import tan, radians


class Wing_support:
    """This is the main support class of ui_main It stores and calculates data through methods."""

    def __init__(self, plane_name, auw, cog, root, tip, span, wash, sweep, dithe, comments):
        """This is the main storing method. It also does some breif calclaiton for numbers needed in later calculation."""
        self.plane_name = plane_name
        self.auw = int(auw)
        self.cog = int(cog)
        self.root = int(root)
        self.tip = int(tip)
        self.span = int(span)
        self.wash = int(wash)
        self.sweep = int(sweep)
        self.dithe = int(dithe)
        self.comments = comments
        average_chord = int(round((self.root + self.tip)/2, 0))
        self.wing_aria = (self.span * average_chord) / 10000

    def calculate_wcl(self):
        """This method calculates the wing cube loading of the aircraft. When it's done with it's boring maths, it returns the WCL."""
        self.wcl = self.auw / self.wing_aria ** 1.5
        return round(self.wcl, 1)

    def calculate_chord(self):
        """This code calculates the distance from the nose of the plane the center of gravity should be placed."""
        # This calculates the mean average chord of the aircraft.
        xmac = (2/3)*((self.root + self.tip) - ((self.root * self.tip)/(self.root + self.tip)))

        # This line calculates the sweep distance of the mac.
        semi_span = self.span/2

        ymac = (semi_span/3)*((self.root + self.tip * 2)/ (self.root + self.tip))
        
        xsweep = ymac * tan(radians(self.sweep))

        # This line adds the distance from the leading edge to the MAC COG with the sweep distance at the MAC to form the distance from the nose where you should place the CG.
        xmac_dist = (self.cog / 100) * xmac

        return round(xsweep + xmac_dist, 2)

    def calculate_sweep(self):
        """This method calculates and returns the sweep distance of the wing."""
        semi_span = self.span / 2

        sweep_dist = semi_span * tan(radians(self.sweep))

        return round(sweep_dist, 0)

    def calculate_aspect(self):
        """This method calculates and returns the aspect ratio of the wing."""
        aspect_ratio = (self.span ** 2) / (self.wing_aria * 10000)

        return round(aspect_ratio, 0)

    def return_veiw(self):
        """This method returns all the nessacary data for the veiw tab (Including the calculations)."""
        plane_list = [self.plane_name, self.calculate_wcl(), self.auw, self.cog, self.calculate_chord(), self.root, self.tip, self.span, self.wash, self.sweep, self.calculate_sweep(), self.calculate_aspect(), self.dithe, self.comments]

        return plane_list

    def return_edit(self):
        """This method returns the nessacary data for the edit tab (This means the base data without the calculations)."""
        plane_list = [self.plane_name, self.auw, self.cog, self.root, self.tip, self.span, self.wash, self.sweep, self.dithe, self.comments]

        return plane_list


class ui_main:
    """This class is responsible for creating and editing the UI."""

    def __init__(self, parent):
        """This is the main defining def segment of the class UI_main. It is used to define all of the tk UI for all three tabs."""
        self.tab_history = [0]
        self.aircraft_list = []
        self.loop_varible = 0

        self.parent = parent

        # region This reigon contains the frame for the tab bar and the code for the tab's HCL
        self.tab_bar = Frame(parent)
        self.tab_bar.pack()

        self.tab_varible = IntVar(value=1)

        self.add_tab_button = Radiobutton(self.tab_bar, text="Add", indicatoron=False, variable=self.tab_varible, value=1, command=lambda: self.tab_change(1), state="disabled")
        self.veiw_tab_button = Radiobutton(self.tab_bar, text="Veiw", indicatoron=False, variable=self.tab_varible, value=2, command=lambda: self.tab_change(2), state="disabled")
        self.edit_tab_button = Radiobutton(self.tab_bar, text="Edit", indicatoron=False, variable=self.tab_varible, value=3, command=lambda: self.tab_change(3), state="disabled")

        self.add_tab_button.grid(column=0, row=0)
        self.veiw_tab_button.grid(column=1, row=0)
        self.edit_tab_button.grid(column=2, row=0)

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


        entry_name_list = [["Name", StringVar(value="")], ["AUW", 0, 1, 10000], ["CoG %", 0, 0, 100], ["Root", 0, 10, 10000], ["Tip", 0, 10, 10000], ["Span", 0, 10, 10000], ["Wash", 0, 0, 15], ["Sweep", 0, 0, 90], ["Dithe", 0, 0, 15], ["Comments", StringVar(value="")]]

        for indiviual in entry_name_list[1:-1]:
            indiviual[1] = (StringVar(value=""))

        Label(entry_tab_name_frame, text=entry_name_list[0][0]).grid(row=0, column=0, padx=10, pady=20)
        Entry(entry_tab_name_frame, textvariable=entry_name_list[0][1]).grid(row=0, column=1, padx=(0, 10))

        variable1 = ""
        variable2 = ""

        # When I wrote this segment of code, Only God and I knew how it worked. Now only God Knows. Good luck.

        for loops, line in enumerate(entry_name_list[1:-1]):
            if variable1 == "":
                variable1 = line
                continue
            elif variable2 == "":
                variable2 = line

                Label(entry_tab_general_frame, text=variable1[0]).grid(row=int((loops+1)/2), column=0, pady=(0, 20), padx=(10, 5))
                Entry(entry_tab_general_frame, textvariable=variable1[1], width=5).grid(row=int((loops+1)/2), column=1, pady=(0, 20), padx=(0, 10))

                Label(entry_tab_general_frame, text=variable2[0]).grid(row=int((loops+1)/2), column=2, pady=(0, 20), padx=(0, 5))
                Entry(entry_tab_general_frame, textvariable=variable2[1], width=5).grid(row=int((loops+1)/2), column=3, pady=(0, 20), padx=(0, 10))

                variable1 = ""
                variable2 = ""

        Label(entry_tab_comments_frame, text=entry_name_list[-1][0]).pack()
        Entry(entry_tab_comments_frame, textvariable=entry_name_list[-1][1], width=30).pack(ipady=3)

        submit_button = Button(entry_tab_comments_frame, text="Submit", height=2, width=20, command=lambda: self.input_validation(entry_name_list, False))
        submit_button.pack(pady=10)

        # endregion

        # region This region contains the code for the veiw tab

        self.veiw_tab_frame = Frame(parent)

        self.veiw_name_frame = Frame(self.veiw_tab_frame)
        self.veiw_name_frame.pack()

        self.veiw_general_frame = Frame(self.veiw_tab_frame)
        self.veiw_general_frame.pack()

        self.veiw_comments_frame = Frame(self.veiw_tab_frame)
        self.veiw_comments_frame.pack()

        self.veiw_name_list = [["Name", StringVar(value="Generic name")], ["WCL"], ["AUW"], ["CoG %"], ["Cog D"], ["Root"], ["Tip"], ["Span"], ["Wash"], ["Sweep A"], ["Sweep D"], ["Aspect"], ["Dithe"], ["Comments", StringVar(value="Loreum ipsum")]]

        for indiviual in self.veiw_name_list[1:-1]:
            indiviual.append(IntVar(value=0))

        Label(self.veiw_name_frame, text=self.veiw_name_list[0][0]).grid(row=0, column=0, padx=10, pady=20)
        Label(self.veiw_name_frame, textvariable=self.veiw_name_list[0][1]).grid(row=0, column=1, padx=(0, 10))

        variable1 = ""
        variable2 = ""

        for loops, line in enumerate(self.veiw_name_list[1:-1]):
            if variable1 == "":
                variable1 = line
                continue
            elif variable2 == "":
                variable2 = line

                Label(self.veiw_general_frame, text=variable1[0] + ":").grid(row=int((loops+1)/2), column=0, pady=(0, 20), padx=(10, 5))
                Label(self.veiw_general_frame, textvariable=variable1[1], width=5).grid(row=int((loops+1)/2), column=1, pady=(0, 20), padx=(0, 10))

                Label(self.veiw_general_frame, text=variable2[0] + ":").grid(row=int((loops+1)/2), column=2, pady=(0, 20), padx=(0, 5))
                Label(self.veiw_general_frame, textvariable=variable2[1], width=5).grid(row=int((loops+1)/2), column=3, pady=(0, 20), padx=(0, 10))
                                               
                variable1 = ""
                variable2 = ""

        Label(self.veiw_comments_frame, text=self.veiw_name_list[-1][0]).pack()
        Label(self.veiw_comments_frame, textvariable=self.veiw_name_list[-1][1], width=30).pack(ipady=3)

        prev_button = Button(self.veiw_comments_frame, text="Prev", height=2, width=5, command=lambda: self.plane_scroll(True))
        next_button = Button(self.veiw_comments_frame, text="Next", height=2, width=5, command=lambda: self.plane_scroll(False))

        prev_button.pack(side="left")
        next_button.pack(side="right")
        # endregion

        # region This region contains the code for the edit tab

        self.edit_tab_frame = Frame(parent)

        edit_tab_name_frame = Frame(self.edit_tab_frame)
        edit_tab_name_frame.pack()

        edit_tab_general_frame = Frame(self.edit_tab_frame)
        edit_tab_general_frame.pack()

        edit_tab_comments_frame = Frame(self.edit_tab_frame)
        edit_tab_comments_frame.pack()

        self.edit_name_list = [["Name", StringVar()], ["AUW", 0, 1, 10000], ["CoG %", 0, 0, 100], ["Root", 0, 10, 10000], ["Tip", 0, 10, 10000], ["Span", 0, 10, 10000], ["Wash", 0, 0, 15], ["Sweep", 0, 0, 90], ["Dithe", 0, 0, 15], ["Comments", StringVar()]]

        for indiviual in self.edit_name_list[1:-1]:
            indiviual[1] = (StringVar(value=""))

        Label(edit_tab_name_frame, text=self.edit_name_list[0][0]).grid(row=0, column=0, padx=10, pady=20)
        Entry(edit_tab_name_frame, textvariable=self.edit_name_list[0][1]).grid(row=0, column=1, padx=(0, 10))

        variable1 = ""
        variable2 = ""

        for loops, line in enumerate(self.edit_name_list[1:-1]):
            if variable1 == "":
                variable1 = line
                continue
            elif variable2 == "":
                variable2 = line

                Label(edit_tab_general_frame, text=variable1[0]).grid(row=int((loops+1)/2), column=0, pady=(0, 20), padx=(10, 5))
                Entry(edit_tab_general_frame, textvariable=variable1[1], width=5).grid(row=int((loops+1)/2), column=1, pady=(0, 20), padx=(0, 10))

                Label(edit_tab_general_frame, text=variable2[0]).grid(row=int((loops+1)/2), column=2, pady=(0, 20), padx=(0, 5))
                Entry(edit_tab_general_frame, textvariable=variable2[1], width=5).grid(row=int((loops+1)/2), column=3, pady=(0, 20), padx=(0, 10))

                variable1 = ""
                variable2 = ""

        Label(edit_tab_comments_frame, text=self.edit_name_list[-1][0]).pack()
        Entry(edit_tab_comments_frame, textvariable=self.edit_name_list[-1][1], width=30).pack(ipady=3)

        submit_button = Button(edit_tab_comments_frame, text="Submit", height=2, width=15, command=lambda: self.input_validation(self.edit_name_list, True))
        prev_button = Button(edit_tab_comments_frame, text="Prev", height=2, width=5, command=lambda: self.plane_scroll(True))
        next_button = Button(edit_tab_comments_frame, text="Next", height=2, width=5, command=lambda: self.plane_scroll(False))

        prev_button.pack(side="left")
        submit_button.pack(side="left", pady=10)
        next_button.pack(side="right")

        # endregion


    def tab_change(self, tab):
        """This method changes the tabs on button press, It does this by packing and unpacking tab - corrosponding frames."""
        print(self.tab_history)
        print(self.tab_history[len(self.tab_history) - 1])
        if self.tab_history[len(self.tab_history) - 1] == 3:
            if self.changed_check() is True:
                tab = 3
                self.tab_varible.set(3)
                return
        self.tab_history.append(tab)

        if tab == 1:
            self.entry_tab_frame.pack()
            self.veiw_tab_frame.pack_forget()
            self.edit_tab_frame.pack_forget()
        elif tab == 2:
            self.entry_tab_frame.pack_forget()
            self.veiw_tab_frame.pack()
            self.edit_tab_frame.pack_forget()
            self.refresh_lists()
        elif tab == 3:
            self.entry_tab_frame.pack_forget()
            self.veiw_tab_frame.pack_forget()
            self.edit_tab_frame.pack()
            self.refresh_lists()
            self.tab_check_list = self.aircraft_list


    def input_validation(self, given_list, edit_state):
        """This method validates the users inputs to check that they are: 1, computable. 2, Within reasonable range. It also ensures that the users fill out all of the boxes instead of leaving some bare. 
        it does this by a series of checks. The first Is by checking the name and the description varibles (If their there. )
        It then checks if the Main varibles are 1, Intergers, 2, existant, and finally, 3, within range"""
        error_list = [] 

        """
        These eight lines do the basic checks on both the Name varible and the description varible. It also stops users from contiuing to add varibles before the name  and comments are added (May change the "comments" to "description")
        """

        if given_list[0][1].get() == "" and given_list[-1][1].get() == "":
            messagebox.showerror(title="Missing alot", message="Give your plane a name and a description")
            return

        elif given_list[0][1].get() == "":
            messagebox.showerror(title="No name", message="Give your plane a name")
            return

        elif given_list[-1][1].get() == "":
            messagebox.showerror(title="No description", message="Give your plane a description")
            return

        # Checks if the has been an entry.

        else: 
            for indavidual_contstriant in given_list[1:-1]:
                if indavidual_contstriant[1].get() == "":
                    error_list.append(f"{indavidual_contstriant[0]} is empty")
                    continue

                # Checks that the entries are intergers

                try:
                    int(indavidual_contstriant[1].get())

                    # Finally checks for range.

                    if int(indavidual_contstriant[1].get()) not in range(indavidual_contstriant[2], indavidual_contstriant[3] + 1):
                        error_list.append(f"{indavidual_contstriant[0]} is out of the range {indavidual_contstriant[2]} - {indavidual_contstriant[3]}")
                except:
                    error_list.append(f"{indavidual_contstriant[0]} is not a valid interger")
                    continue

        # Forms a printable string and shows it via messagebox

        error_string = ""
        for error in error_list:
            error_string += error + "\n" 

        if error_string != "":
            messagebox.showerror(title="ERRORS", message=error_string)
            return

        # This else contingency runs if there are no errors on the basic level. These lines, 1: Check if the user entered the same plane twice, and 2, Adds the planes to the list if the check passes

        else:
            for aircraft in self.aircraft_list:
                if aircraft.plane_name == given_list[0][1].get():
                    if edit_state is True:
                        messagebox.showerror(title="Repeat", message= "You cannot add the same plane twice (Change the name to update plane)")
                    else:
                        messagebox.showerror(title="Repeat", message= "You cannot add the same plane twice (Change the name)")
                    return
            else:
                print(given_list[0])
                if edit_state == True:
                    self.aircraft_list[self.loop_varible] = Wing_support(given_list[0][1].get(),given_list[1][1].get(),given_list[2][1].get(),given_list[3][1].get(),given_list[4][1].get(),given_list[5][1].get(),given_list[6][1].get(),given_list[7][1].get(),given_list[8][1].get(), given_list[9][1].get())

                    self.refresh_lists()
                else: 
                    self.aircraft_list.append(Wing_support(given_list[0][1].get(),given_list[1][1].get(),given_list[2][1].get(),given_list[3][1].get(),given_list[4][1].get(),given_list[5][1].get(),given_list[6][1].get(),given_list[7][1].get(),given_list[8][1].get(), given_list[9][1].get()))
                
                self.add_tab_button.config(state="active")
                self.edit_tab_button.config(state="active")
                self.veiw_tab_button.config(state="active")

    
    def plane_scroll(self, direction):
        """This method is what will enable the left/right buttons to work in the veiw and edit menus"""
        # direction key: Left == True, Right == False

        if direction == True:
            self.loop_varible -= 1
            if self.loop_varible < 0:
                self.loop_varible = len(self.aircraft_list) - 1
        else:
            self.loop_varible += 1
            if self.loop_varible > len(self.aircraft_list) - 1:
                self.loop_varible = 0

        #Loop key, Editing == true, veiwing == false
        self.refresh_lists()


    def refresh_lists(self):
        """This method refreshes both the edit and veiw lists. It works by redefining the lists, hence, updating them.
        This method was created as I was having trouble updating the data in the edit tab."""
        veiw_return = self.aircraft_list[self.loop_varible].return_veiw()
        for loop, constriant in enumerate(self.veiw_name_list):
            constriant[1].set(veiw_return[loop])

        edit_return = self.aircraft_list[self.loop_varible].return_edit()
        for loop, constriant in enumerate(self.edit_name_list):
            constriant[1].set(edit_return[loop])
    

    def changed_check(self):
        """This method checks if the user has edited the data in the edit tab without saving. It works by comparing the constanly updating daya in the edit_name_list to the static data in the support class. If the data isn't the same, the data returns True, which is then delt to by the tab change method."""
        current_aircraft_list = self.aircraft_list[self.loop_varible].return_edit()
        
        for loop, constraint  in enumerate(self.edit_name_list):
            if str(constraint[1].get()) != str(current_aircraft_list[loop]):
                messagebox.showwarning("Unsaved Changes", "You have edited the data. Please 'Submit' your changes before switching tabs.")
                return True
        else:
            return False


if __name__ == "__main__":
    root = Tk()
    new_class = ui_main(root)
    root.mainloop()
