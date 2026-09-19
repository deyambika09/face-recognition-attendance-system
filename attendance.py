from tkinter import *
from tkinter import ttk, messagebox
from database import connect
from datetime import datetime



# =========================
# Load Attendance Data
# =========================

def load_data():

    for row in table.get_children():
        table.delete(row)


    con = connect()
    cur = con.cursor()


    cur.execute(
        """
        SELECT
        roll,
        name,
        date,
        time
        FROM attendance
        ORDER BY date DESC
        """
    )


    rows = cur.fetchall()


    for row in rows:

        table.insert(
            "",
            END,
            values=row
        )


    con.close()


    update_count()



# =========================
# Search Attendance
# =========================

def search_data():

    roll = search_entry.get()


    for row in table.get_children():
        table.delete(row)



    con = connect()
    cur = con.cursor()



    cur.execute(
        """
        SELECT
        roll,
        name,
        date,
        time
        FROM attendance
        WHERE roll=%s
        """,
        (roll,)
    )


    rows = cur.fetchall()



    for row in rows:

        table.insert(
            "",
            END,
            values=row
        )


    con.close()





# =========================
# Clear Search
# =========================

def clear_search():

    search_entry.delete(
        0,
        END
    )

    load_data()





# =========================
# Count Attendance
# =========================

def update_count():

    con = connect()

    cur = con.cursor()



    # Total attendance

    cur.execute(
        "SELECT COUNT(*) FROM attendance"
    )

    total = cur.fetchone()[0]



    total_label.config(
        text="Total Attendance : "+str(total)
    )



    # Today attendance

    today = datetime.now().date()



    cur.execute(
        """
        SELECT COUNT(*)
        FROM attendance
        WHERE date=%s
        """,
        (today,)
    )


    today_count = cur.fetchone()[0]



    today_label.config(
        text="Today's Present : "+str(today_count)
    )



    con.close()





# =========================
# Main Window
# =========================

root = Tk()


root.title(
    "Attendance Report"
)


root.geometry(
    "850x550"
)


root.configure(
    bg="#e6f2ff"
)




# =========================
# Header
# =========================

Label(
    root,
    text="ABC PUBLIC SCHOOL",
    font=("Arial",26,"bold"),
    bg="#e6f2ff",
    fg="#003366"
).pack(
    pady=10
)


Label(
    root,
    text="Student Attendance Report",
    font=("Arial",18,"bold"),
    bg="#e6f2ff"
).pack()





# =========================
# Search Frame
# =========================

search_frame = Frame(
    root,
    bg="#e6f2ff"
)

search_frame.pack(
    pady=15
)



Label(
    search_frame,
    text="Search Roll:",
    font=("Arial",12,"bold"),
    bg="#e6f2ff"
).grid(
    row=0,
    column=0,
    padx=5
)



search_entry = Entry(
    search_frame,
    font=("Arial",12)
)

search_entry.grid(
    row=0,
    column=1,
    padx=5
)



Button(
    search_frame,
    text="Search",
    command=search_data
).grid(
    row=0,
    column=2,
    padx=5
)



Button(
    search_frame,
    text="Refresh",
    command=load_data
).grid(
    row=0,
    column=3,
    padx=5
)



Button(
    search_frame,
    text="Clear",
    command=clear_search
).grid(
    row=0,
    column=4,
    padx=5
)





# =========================
# Table
# =========================

frame = Frame(root)

frame.pack(
    pady=10
)



columns = (
    "Roll",
    "Name",
    "Date",
    "Time"
)



table = ttk.Treeview(
    frame,
    columns=columns,
    show="headings",
    height=15
)



for col in columns:

    table.heading(
        col,
        text=col
    )


    table.column(
        col,
        width=150
    )


table.pack()





# =========================
# Count Section
# =========================

count_frame = Frame(
    root,
    bg="#e6f2ff"
)

count_frame.pack(
    pady=15
)



total_label = Label(
    count_frame,
    text="Total Attendance : 0",
    font=("Arial",12,"bold"),
    bg="#e6f2ff"
)

total_label.grid(
    row=0,
    column=0,
    padx=30
)



today_label = Label(
    count_frame,
    text="Today's Present : 0",
    font=("Arial",12,"bold"),
    bg="#e6f2ff"
)

today_label.grid(
    row=0,
    column=1,
    padx=30
)





# Load data first time

load_data()



root.mainloop()
