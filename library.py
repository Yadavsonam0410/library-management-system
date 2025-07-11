from tkinter import *
from tkinter import ttk
import mysql.connector
from tkinter import messagebox  

class LibraryManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1350x700+0+0")

        #-----------------------------------variables---------------------------------
        self.member_var = StringVar()
        self.prnno_var = StringVar()
        self.id_var = StringVar()            
        self.firstname_var = StringVar()
        self.lastname_var = StringVar()        
        self.address1_var = StringVar()
        self.address2_var = StringVar()
        self.postcode_var = StringVar()
        self.mobileno_var = StringVar()
        self.bookid_var = StringVar()

        self.booktitle_var = StringVar()
        self.author_var = StringVar()
        self.dateborrowed_var = StringVar()
        self.datedue_var = StringVar() 
        self.daysonbook_var = StringVar()
        self.latereturnfine_var = StringVar()
        self.dateoverdue_var = StringVar()
        self.actualprice_var = StringVar()

        # Title
        lbltitle = Label(self.root, text="Library Management System", bg="powder blue", fg="green", bd=20, relief=RIDGE, font=("times new roman", 40, "bold"),padx=2,pady=6)
        lbltitle.pack(side=TOP, fill=X)

        frame = Frame(self.root, bd=12, relief=RIDGE, padx=20, bg="powder blue")
        frame.place(x=0, y=130, width=1530, height=400) 
        # ---------------------------------Left Frame---------------------------
        DataFrameLeft = LabelFrame(frame, text="Library Membership Information", bg="powder blue", fg="green", bd=12, relief=RIDGE, font=("times new roman", 12, "bold"))
        DataFrameLeft.place(x=0, y=5, width=900, height=350)

        lblMember = Label(DataFrameLeft, bg="powder blue", text="Member Type", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblMember.grid(row=0, column=0, sticky=W)

        comboMember = ttk.Combobox(DataFrameLeft, textvariable=self.member_var, font=("times new roman", 12,"bold"),width=29, state="readonly")
        comboMember['values'] = ("Admin Staff", "Student", "Lecturer")
        comboMember.grid(row=0,column=1)

        lblref  = Label(DataFrameLeft, bg="powder blue", text="PRN No.", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblref.grid(row=1, column=0, sticky=W)  
        txtref = Entry(DataFrameLeft, font=("times new roman", 13, "bold"),textvariable=self.prnno_var, width=29)
        txtref.grid(row=1, column=1)

        lblTitle  = Label(DataFrameLeft, bg="powder blue", text="ID No", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblTitle.grid(row=2, column=0, sticky=W)  
        txtTitle = Entry(DataFrameLeft, font=("times new roman", 13, "bold"),textvariable=self.id_var, width=29)
        txtTitle.grid(row=2, column=1)

        lblFirstName  = Label(DataFrameLeft, bg="powder blue", text="First Name", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblFirstName.grid(row=3, column=0, sticky=W)    
        txtFirstName = Entry(DataFrameLeft, font=("times new roman", 13, "bold"), textvariable=self.firstname_var, width=29)
        txtFirstName.grid(row=3, column=1)      

        lblLastName  = Label(DataFrameLeft, bg="powder blue", text="Last Name", font=("times new roman", 12, "bold"), padx=2, pady=6)   
        lblLastName.grid(row=4, column=0, sticky=W)    
        txtLastName = Entry(DataFrameLeft, font=("times new roman", 13, "bold"), textvariable=self.lastname_var, width=29)
        txtLastName.grid(row=4, column=1)
       
        lblAddress1  = Label(DataFrameLeft, bg="powder blue", text="Address1", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblAddress1.grid(row=5, column=0, sticky=W)
        txtAddress1 = Entry(DataFrameLeft, font=("times new roman", 13, "bold"),textvariable=self.address1_var, width=29)
        txtAddress1.grid(row=5, column=1)

        lblAddress2  = Label(DataFrameLeft, bg="powder blue", text="Address 2", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblAddress2.grid(row=6, column=0, sticky=W)
        txtAddress2 = Entry(DataFrameLeft, font=("times new roman", 13, "bold"), textvariable=self.address2_var, width=29)
        txtAddress2.grid(row=6, column=1)
        
        lblPostCode  = Label(DataFrameLeft, bg="powder blue", text="PostCode", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblPostCode.grid(row=7, column=0, sticky=W)  
        txtPostCode = Entry(DataFrameLeft, font=("times new roman", 13, "bold"), textvariable=self.postcode_var, width=29)
        txtPostCode.grid(row=7, column=1)

        lblMobileNo  = Label(DataFrameLeft, bg="powder blue", text="Mobile No.", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblMobileNo.grid(row=8, column=0, sticky=W)
        txtMobileNo = Entry(DataFrameLeft, font=("times new roman", 13, "bold"), textvariable=self.mobileno_var, width=29)
        txtMobileNo.grid(row=8, column=1)
        
        lblBookId  = Label(DataFrameLeft, bg="powder blue", text="BookId", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblBookId.grid(row=0, column=2, sticky=W)    
        txtBookId = Entry(DataFrameLeft, font=("times new roman", 12, "bold"),textvariable=self.bookid_var, width=29)
        txtBookId.grid(row=0, column=3)

        lblBookTitle  = Label(DataFrameLeft, bg="powder blue", text="Book Title", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblBookTitle.grid(row=1, column=2, sticky=W)
        txtBookTitle = Entry(DataFrameLeft, font=("times new roman", 12, "bold"),textvariable=self.booktitle_var, width=29)
        txtBookTitle.grid(row=1, column=3)

        lblAuthor  = Label(DataFrameLeft, bg="powder blue", text="Author", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblAuthor.grid(row=2, column=2, sticky=W)
        txtAuthor = Entry(DataFrameLeft, font=("times new roman", 12, "bold"), textvariable=self.author_var,width=29)
        txtAuthor.grid(row=2, column=3)
  
        lblDateBorrowed  = Label(DataFrameLeft, bg="powder blue", text="DateBorrowed", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblDateBorrowed.grid(row=3, column=2, sticky=W)
        txtDateBorrowed = Entry(DataFrameLeft, font=("times new roman", 12, "bold"), textvariable=self.dateborrowed_var,width=29)
        txtDateBorrowed.grid(row=3, column=3)

        lblDateDue  = Label(DataFrameLeft, bg="powder blue", text="Date Due", font=("times new roman", 12, "bold"), padx=2, pady=6) 
        lblDateDue.grid(row=4, column=2, sticky=W)
        txtDateDue = Entry(DataFrameLeft, font=("times new roman", 12, "bold"),textvariable=self.datedue_var, width=29)
        txtDateDue.grid(row=4, column=3)

        lblDaysOnBook  = Label(DataFrameLeft, bg="powder blue", text="Days On Book", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblDaysOnBook.grid(row=5, column=2, sticky=W)          
        txtDaysOnBook = Entry(DataFrameLeft, font=("times new roman", 12, "bold"), textvariable=self.daysonbook_var, width=29)
        txtDaysOnBook.grid(row=5, column=3)

        lblLateReturnFine = Label(DataFrameLeft, bg="powder blue", text="Late Return Fine", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblLateReturnFine.grid(row=6, column=2, sticky=W)
        txtLateReturnFine = Entry(DataFrameLeft, font=("times new roman", 12, "bold"),textvariable=self.latereturnfine_var, width=29)
        txtLateReturnFine.grid(row=6, column=3)
        
        lblDateOverdate  = Label(DataFrameLeft, bg="powder blue", text="Date Over Due", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblDateOverdate.grid(row=7, column=2, sticky=W)
        txtDateOverdate = Entry(DataFrameLeft, font=("times new roman", 12, "bold"),textvariable=self.dateoverdue_var, width=29)
        txtDateOverdate.grid(row=7, column=3)

        lblActualPrice  = Label(DataFrameLeft, bg="powder blue", text="Actual Price", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblActualPrice.grid(row=8, column=2, sticky=W)
        txtActualPrice = Entry(DataFrameLeft, font=("times new roman", 12, "bold"), textvariable=self.actualprice_var,width=29)
        txtActualPrice.grid(row=8, column=3)
        
       #--------------------------------Right Frame--------------------------- 
        DataFrameRight = LabelFrame(frame, text="Book Details", bg="powder blue", fg="green", bd=12, relief=RIDGE, font=("times new roman", 12, "bold"))
        DataFrameRight.place(x=870, y=5, width=600, height=350)

        self.txtBox = Text(DataFrameRight, font=("times new roman", 12, "bold"), width=45, height=16, padx=2, pady=6)
        self.txtBox.grid(row=0, column=2)

        listScrollbar = Scrollbar(DataFrameRight)
        listScrollbar.grid(row=0, column=1, sticky='ns')
        


        listBooks = ["Head First Book", "Learn Python The Hard Way", "Python Programming", "Secrete Rahshy", "Python CookBook", "Into to Meachine Learning", "Machine techno", "My Python", "Joss Ellif guru", "Python for Data Science", "Python for AI", "Python for ML", "Python for Big Data", "Python for Web Development", "Python for Game Development", "Python for Automation", "Python for Robotics", "Python for IoT", "Python for Cloud Computing", "Python for Cybersecurity"]
        
        listbox = Listbox(DataFrameRight, font=("times new roman", 12, "bold"), width=20, height=16)
        listbox.grid(row=0, column=0, padx=4)
        listScrollbar.config(command=listbox.yview)  

        for item in listBooks:
            listbox.insert(END, item)
       
        # ---------------------------------Buttons Frame---------------------------
        Framebutton = Frame(self.root, bd=12, relief=RIDGE, padx=20, bg="powder blue")
        Framebutton.place(x=0, y=530, width=1530, height=70) 


        btnAddData = Button(Framebutton, command=self.adda_data, text="Add Data", font=("times new roman", 12, "bold"), width=19, bg="blue", fg="white")
        btnAddData.grid(row=0, column=0)
       
        # TODO: Implement Show, Update, Delete, Reset button functionality
        btnShowData = Button(Framebutton, text="Show Data", font=("times new roman", 12, "bold"), width=19, bg="blue", fg="white")
        btnShowData.grid(row=0, column=1)
        btnUpdate = Button(Framebutton, text="Update", font=("times new roman", 12, "bold"), width=19, bg="blue", fg="white")
        btnUpdate.grid(row=0, column=2)
        btnDelete = Button(Framebutton, text="Delete", font=("times new roman", 12, "bold"), width=19, bg="blue", fg="white")
        btnDelete.grid(row=0, column=3)
        btnReset = Button(Framebutton, text="Reset", font=("times new roman", 12, "bold"), width=19, bg="blue", fg="white")
        btnReset.grid(row=0, column=4)

        btnRefresh = Button(Framebutton, text="Refresh", font=("times new roman", 12, "bold"), width=19, bg="green", fg="white", command=self.refresh_table)
        btnRefresh.grid(row=0, column=5)
        btnFillTest = Button(Framebutton, text="Fill Test Data", font=("times new roman", 12, "bold"), width=19, bg="orange", fg="black", command=self.fill_test_data)
        btnFillTest.grid(row=0, column=6)
        btnExit = Button(Framebutton, text="Exit", font=("times new roman", 12, "bold"), width=19, bg="blue", fg="white", command=self.root.quit)
        btnExit.grid(row=0, column=7)
    def refresh_table(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="librarymanagement")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM library")
            rows = my_cursor.fetchall()
            self.library_table.delete(*self.library_table.get_children())
            for row in rows:
                self.library_table.insert("", "end", values=row)
            conn.close()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {e}")
    def fill_test_data(self):
        self.member_var.set("Student")
        self.prnno_var.set("PRN123456")
        self.id_var.set("ID987654")
        self.firstname_var.set("TestFirst")
        self.lastname_var.set("TestLast")
        self.address1_var.set("123 Test St")
        self.address2_var.set("Suite 456")
        self.postcode_var.set("123456")
        self.mobileno_var.set("9876543210")
        self.bookid_var.set("BID001")
        self.booktitle_var.set("Python Programming")
        self.author_var.set("John Doe")
        self.dateborrowed_var.set("2025-07-11")
        self.datedue_var.set("2025-07-18")
        self.daysonbook_var.set("7")
        self.latereturnfine_var.set("0")
        self.dateoverdue_var.set("")
        self.actualprice_var.set("500")
        
        # ---------------------------------Information Frame---------------------------
        FrameDetails = Frame(self.root, bd=12, relief=RIDGE, padx=20, bg="powder blue")
        FrameDetails.place(x=0, y=600, width=1530, height=195) 

   
        Table_Frame = LabelFrame(FrameDetails, bg="powder blue", bd=6, relief=RIDGE)
        Table_Frame.place(x=0, y=2, width=1460, height= 170)
 
        xscroll = ttk.Scrollbar(Table_Frame, orient=HORIZONTAL)
        yscroll = ttk.Scrollbar(Table_Frame, orient=VERTICAL)



        self.library_table = ttk.Treeview(Table_Frame, columns=("MemberType", "PRN_No", "Title", "FirstName", "LastName", "Address1", "Address2", "PostCode", "MobileNo", "BookId", "BookTitle", "Author", "DateBorrowed", "DateDue", "DaysOnBook", "LateReturnFine", "DateOverDue", "ActualPrice"), xscrollcommand=xscroll.set, yscrollcommand=yscroll.set)
        xscroll.pack(side=BOTTOM, fill=X)
        yscroll.pack(side=RIGHT, fill=Y)

        xscroll.config(command=self.library_table.xview)
        yscroll.config(command=self.library_table.yview) 


        self.library_table.heading("MemberType", text="Member Type")
        self.library_table.heading("PRN_No", text="PRN No.")
        self.library_table.heading("Title", text="Title")
        self.library_table.heading("FirstName", text="First Name")
        self.library_table.heading("LastName", text="Last Name")
        self.library_table.heading("Address1", text="Address 1")
        self.library_table.heading("Address2", text="Address 2")
        self.library_table.heading("PostCode", text="Post Code")
        self.library_table.heading("MobileNo", text="Mobile No.")
        self.library_table.heading("BookId", text="Book Id")
        self.library_table.heading("BookTitle", text="Book Title")
        self.library_table.heading("Author", text="Author")
        self.library_table.heading("DateBorrowed", text="Date Borrowed")
        self.library_table.heading("DateDue", text="Date Due")
        self.library_table.heading("DaysOnBook", text="Days On Book")   
        self.library_table.heading("LateReturnFine", text="Late Return Fine")
        self.library_table.heading("DateOverDue", text="Date Over Due") 
        self.library_table.heading("ActualPrice", text="Actual Price")
        
        self.library_table['show'] = 'headings'
        self.library_table.pack(fill=BOTH, expand=1)

        self.library_table.column("MemberType", width=100)
        self.library_table.column("PRN_No", width=100)
        self.library_table.column("Title", width=100) 
        self.library_table.column("FirstName", width=100)
        self.library_table.column("LastName", width=100)
        self.library_table.column("Address1", width=100)
        self.library_table.column("Address2", width=100)
        self.library_table.column("PostCode", width=100)
        self.library_table.column("MobileNo", width=100)
        self.library_table.column("BookId", width=100)
        self.library_table.column("BookTitle", width=100)
        self.library_table.column("Author", width=100)
        self.library_table.column("DateBorrowed", width=100)
        self.library_table.column("DateDue", width=100)
        self.library_table.column("DaysOnBook", width=100)
        self.library_table.column("LateReturnFine", width=100)  
        self.library_table.column("DateOverDue", width=100)
        self.library_table.column("ActualPrice", width=100)
      
    def adda_data(self):
        # Basic validation for required fields
        if not self.member_var.get() or not self.prnno_var.get() or not self.id_var.get():
            messagebox.showerror("Error", "Please fill all required fields (Member Type, PRN No., ID No)")
            return
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="librarymanagement")
            my_cursor = conn.cursor()
            my_cursor.execute("INSERT INTO library VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                              (self.member_var.get(),
                               self.prnno_var.get(),
                               self.id_var.get(),
                               self.firstname_var.get(),
                               self.lastname_var.get(),
                               self.address1_var.get(),
                               self.address2_var.get(),
                               self.postcode_var.get(),
                               self.mobileno_var.get(),
                               self.bookid_var.get(),
                               self.booktitle_var.get(),
                               self.author_var.get(),
                               self.dateborrowed_var.get(),
                               self.datedue_var.get(),
                               self.daysonbook_var.get(),
                               self.latereturnfine_var.get(),
                               self.dateoverdue_var.get(),
                               self.actualprice_var.get()))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Data Added Successfully")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {e}")

if __name__ == "__main__":
    root = Tk()
    obj  = LibraryManagementSystem(root)
    root.mainloop()

        # Add more components and functionality as needed