import tkinter as tk
command = 'stop'
def window_creation(callback):
    window = tk.Tk()
    def update_ros():
            callback()
            window.after(10, update_ros)
    window.title("FOSSBot Control GUI")
    window.geometry("400x400")
    window.resizable(False, False)
    canvas = tk.Canvas(
        window,
        width=400,
        height=400,
        bg="#151b26",
        highlightthickness=0
    )
    canvas.pack()
    canvas.create_rectangle(
        150, 0, 250, 150,
        fill="#25364b", outline="#405570"
    )
    canvas.create_text(
        200, 60, text="↑",
        fill="white", font=("Arial", 40)
    )
    canvas.create_text(
        200, 120, text="FORWARD",
        fill="white", font=("Arial", 11, "bold")
    )

    canvas.create_rectangle(
        150, 250, 250, 400,
        fill="#25364b", outline="#405570"
    )
    canvas.create_text(
        200, 310, text="↓",
        fill="white", font=("Arial", 40)
    )
    canvas.create_text(
        200, 370, text="BACKWARD",
        fill="white", font=("Arial", 11, "bold")
    )
    canvas.create_rectangle(
        0, 150, 150, 250,
        fill="#25364b", outline="#405570"
    )
    canvas.create_text(
        75, 185, text="←",
        fill="white", font=("Arial", 40)
    )
    canvas.create_text(
        75, 230, text="LEFT",
        fill="white", font=("Arial", 11, "bold")
    )
    canvas.create_rectangle(
        250, 150, 400, 250,
        fill="#25364b", outline="#405570"
    )
    canvas.create_text(
        325, 185, text="→",
        fill="white", font=("Arial", 40)
    )
    canvas.create_text(
        325, 230, text="RIGHT",
        fill="white", font=("Arial", 11, "bold")
    )
    canvas.create_rectangle(
        150, 150, 250, 183,
        fill="#166534", outline="#405570"
    )
    canvas.create_text(
        200, 166, text="+ SPEED",
        fill="white", font=("Arial", 10, "bold")
    )
    canvas.create_rectangle(
        150, 183, 250, 216,
        fill="#b91c1c", outline="#405570"
    )
    canvas.create_text(
        200, 199, text="STOP",
        fill="white", font=("Arial", 11, "bold")
    )

    canvas.create_rectangle(
        150, 216, 250, 250,
        fill="#92400e", outline="#405570"
    )
    canvas.create_text(
        200, 233, text="- SPEED",
        fill="white", font=("Arial", 10, "bold")
    )
    canvas.bind("<Button-1>", logic)
    window.after(10, update_ros)
    window.mainloop()

def logic(coordinate):
    global command
    if(coordinate.x > 150 and coordinate.x < 250 and coordinate.y < 150):
        print('forward')
        command = 'forward'
    if(coordinate.x > 150 and coordinate.x < 250 and coordinate.y > 250):
        print('backward')
        command = 'backward'    
    if(coordinate.y > 150 and coordinate.y < 250 and coordinate.x < 150):
        print('left')
        command = 'left'
    if(coordinate.y > 150 and coordinate.y < 250 and coordinate.x > 250):
        print('right') 
        command = 'right'   
    if(coordinate.x > 150 and coordinate.x < 250 and coordinate.y > 150 and coordinate.y < 183):
        print('increase speed')
        command = 'increase speed'
    if(coordinate.x > 150 and coordinate.x < 250 and coordinate.y > 183 and coordinate.y < 216):
        print('STOP')
        command = 'stop'
    if(coordinate.x > 150 and coordinate.x < 250 and coordinate.y > 216 and coordinate.y < 249):
        print('decrease speed')
        command = 'decrease speed'   
        
    print(f"X: {coordinate.x}, Y: {coordinate.y}")
if __name__ == "__main__":
    window_creation()
    
def SendCommand():
    return command