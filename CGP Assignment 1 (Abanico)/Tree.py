import tkinter as tk

root = tk.Tk()
root.title("Tree Drawing")

canvas = tk.Canvas(root, width=500, height=400, bg="skyblue")
canvas.pack()

canvas.create_rectangle(0, 300, 500, 400, fill="green")

canvas.create_rectangle(220, 200, 260, 300, fill="brown")

canvas.create_oval(180, 120, 300, 240, fill="darkgreen")
canvas.create_oval(200, 80, 280, 180, fill="green")
canvas.create_oval(150, 150, 250, 260, fill="green")
canvas.create_oval(250, 150, 350, 260, fill="green")

canvas.create_oval(380, 20, 460, 100, fill="yellow")

canvas.create_line(420, 10, 420, 20)
canvas.create_line(420, 100, 420, 110)
canvas.create_line(370, 60, 380, 60)
canvas.create_line(460, 60, 470, 60)

canvas.create_text(250, 380, text="Abanico, Aldrean D.", font=("Arial", 12))

root.mainloop()