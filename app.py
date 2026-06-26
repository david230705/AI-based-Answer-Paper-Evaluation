import tkinter as tk
from tkinter import filedialog, messagebox
from main import run_evaluation, run_evaluation_with_gemini


def browse_answer_key():
    answer_key_var.set(
        filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    )


def browse_student():
    student_var.set(
        filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    )


def evaluate():
    if not answer_key_var.get() or not student_var.get():
        messagebox.showerror("Error", "Please select both files")
        return

    try:
        status_label.config(text="Processing...", fg="blue")
        root.update()

        if use_ai_var.get():
            score, pdf_path = run_evaluation_with_gemini(
                answer_key_var.get(),
                student_var.get()
            )
        else:
            score, pdf_path = run_evaluation(
                answer_key_var.get(),
                student_var.get()
            )

        result_label.config(text=f"Final Score: {score} / 40", fg="green")
        pdf_label.config(text=f"Saved in: {pdf_path}", fg="black")
        status_label.config(text="Completed ✔", fg="green")

    except Exception as e:
        messagebox.showerror("Error", str(e))
        status_label.config(text="Error ❌", fg="red")


# ---------------- UI DESIGN ----------------

root = tk.Tk()
root.title("AI Exam Evaluation System")
root.geometry("720x500")
root.configure(bg="#eaf2f8")

answer_key_var = tk.StringVar()
student_var = tk.StringVar()
use_ai_var = tk.BooleanVar()

# Title
tk.Label(root,
         text="Smart AI Exam Evaluation",
         font=("Helvetica", 18, "bold"),
         bg="#eaf2f8",
         fg="#2c3e50").pack(pady=15)

# Frame
frame = tk.Frame(root, bg="white", padx=20, pady=20)
frame.pack(padx=20, pady=10, fill="both", expand=True)

# Answer Key
tk.Label(frame, text="Answer Key PDF", bg="white").pack(anchor="w")
tk.Entry(frame, textvariable=answer_key_var, width=80).pack(pady=5)
tk.Button(frame, text="Browse", command=browse_answer_key,
          bg="#3498db", fg="white").pack(pady=5)

# Student PDF
tk.Label(frame, text="Student Answer PDF", bg="white").pack(anchor="w")
tk.Entry(frame, textvariable=student_var, width=80).pack(pady=5)
tk.Button(frame, text="Browse", command=browse_student,
          bg="#3498db", fg="white").pack(pady=5)

# Checkbox
tk.Checkbutton(frame,
               text="Enable AI Evaluation (Gemini)",
               variable=use_ai_var,
               bg="white").pack(pady=10)

# Evaluate Button
tk.Button(frame,
          text="Evaluate",
          command=evaluate,
          width=25,
          height=2,
          bg="#2ecc71",
          fg="white",
          font=("Arial", 11, "bold")).pack(pady=15)

# Status
status_label = tk.Label(frame, text="Ready", bg="white", fg="black")
status_label.pack()

# Result
result_label = tk.Label(frame,
                        text="Final Score: -",
                        font=("Arial", 14, "bold"),
                        bg="white")
result_label.pack(pady=10)

# PDF path
pdf_label = tk.Label(frame,
                     text="",
                     font=("Arial", 10),
                     bg="white",
                     wraplength=600)
pdf_label.pack()

root.mainloop()