from tkinter import *
from tkinter import messagebox
import subprocess
import sys
import os



# =========================
# Run Python Files
# =========================

def run_file(filename):

    try:

        file_path = os.path.join(
            os.path.dirname(__file__),
            filename
        )


        if not os.path.exists(file_path):

            messagebox.showerror(
                "File Missing",
                filename + " not found"
            )

            return



        subprocess.Popen(
            [sys.executable, file_path],
            cwd=os.path.dirname(__file__)
        )


    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )





# =========================
# Button Functions
# =========================

def open_register():

    run_file("register.py")



def open_capture():

    run_file("capture.py")



def open_train():

    run_file("train.py")



def open_recognize():

    run_file("recognize.py")



def open_attendance():

    run_file("attendance.py")





# =========================
# Main Window
# =========================

root = Tk()

root.title(
    "School Face Recognition Attendance System"
)


root.geometry(
    "600x650"
)


root.resizable(
    False,
    False
)


root.configure(
    bg="#e6f2ff"
)




# =========================
# Heading
# =========================

Label(
    root,
    text="ABC PUBLIC SCHOOL",
    font=("Arial",26,"bold"),
    bg="#e6f2ff",
    fg="#003366"
).pack(
    pady=20
)



Label(
    root,
    text="Face Recognition Attendance System",
    font=("Arial",16,"bold"),
    bg="#e6f2ff"
).pack(
    pady=5
)





# =========================
# Button Style
# =========================

style = {
    "width":30,
    "height":2,
    "font":("Arial",12,"bold")
}




Button(
    root,
    text="Register Student",
    command=open_register,
    **style
).pack(pady=10)



Button(
    root,
    text="Capture Student Face",
    command=open_capture,
    **style
).pack(pady=10)



Button(
    root,
    text="Train Face Dataset",
    command=open_train,
    **style
).pack(pady=10)



Button(
    root,
    text="Take Attendance",
    command=open_recognize,
    **style
).pack(pady=10)



Button(
    root,
    text="View Attendance Report",
    command=open_attendance,
    **style
).pack(pady=10)



Button(
    root,
    text="Exit",
    command=root.destroy,
    **style
).pack(pady=10)





# =========================
# Start App
# =========================

root.mainloop()
