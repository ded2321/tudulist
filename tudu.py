import tkinter as tk
from tkinter import messagebox

class TodoList:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('ТУДУ ЛИСТ')
        self.root.geometry("700x550")
        self.root.configure(bg='#e8f4f8')
        
        tk.Label(
            self.root,
            text="Список дел",
            font=("Arial", 20, "bold"),
            bg='#e8f4f8',
            fg='#5a9bb5'
        ).pack(pady=15)
        
        self.entry = tk.Entry(
            self.root,
            font=("Arial", 12),
            bg='white',
            fg='#5a9bb5'
        )
        self.entry.pack(pady=5, padx=20, fill='x')
        self.entry.bind('<Return>', lambda x: self.add_task())
        
        tk.Button(
            self.root,
            text="Добавить",
            font=("Arial", 11),
            bg='#9ec8d9',
            fg='white',
            activebackground='#8bbccf',
            cursor='hand2',
            command=self.add_task
        ).pack(pady=5)
        
        list_frame = tk.Frame(self.root, bg='#e8f4f8')
        list_frame.pack(pady=10, padx=20, fill='both', expand=True)

        self.canvas = tk.Canvas(list_frame, bg='#e8f4f8', highlightthickness=0)
        scrollbar = tk.Scrollbar(list_frame, orient='vertical', command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side='right', fill='y')
        self.canvas.pack(side='left', fill='both', expand=True)
        
        self.tasks_frame = tk.Frame(self.canvas, bg='#e8f4f8')
        self.canvas.create_window((0, 0), window=self.tasks_frame, anchor='nw')
        
        self.tasks_frame.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox('all')))
        self.canvas.bind('<Configure>', lambda e: self.canvas.itemconfig('all', width=e.width))

        bottom_frame = tk.Frame(self.root, bg='#e8f4f8')
        bottom_frame.pack(pady=10, fill='x')
        
        tk.Button(
            bottom_frame,
            text="Выполнено",
            font=("Arial", 10),
            bg='#7fb4c9',
            fg='white',
            activebackground='#6ea4bc',
            cursor='hand2',
            command=self.toggle_done
        ).pack(side='left', padx=10, expand=True, fill='x')
        
        tk.Button(
            bottom_frame,
            text="Удалить",
            font=("Arial", 10),
            bg='#c98b8b',
            fg='white',
            activebackground='#bc7a7a',
            cursor='hand2',
            command=self.delete_task
        ).pack(side='right', padx=10, expand=True, fill='x')
        

        self.counter_label = tk.Label(
            self.root,
            text="Всего: 0",
            font=("Arial", 10),
            bg='#e8f4f8',
            fg='#5a9bb5'
        )
        self.counter_label.pack(pady=5)
        
        self.tasks = []
        self.selected = None
        
    def add_task(self):
        text = self.entry.get().strip()
        if text:
            self.tasks.append([text, False])
            self.entry.delete(0, tk.END)
            self.refresh()
        else:
            messagebox.showwarning('Ошибка', 'Введите задачу!')
    
    def toggle_done(self):
        if self.selected is not None and self.selected < len(self.tasks):
            self.tasks[self.selected][1] = not self.tasks[self.selected][1]
            self.refresh()
    
    def delete_task(self):
        if self.selected is not None and self.selected < len(self.tasks):
            del self.tasks[self.selected]
            self.selected = None
            self.refresh()
    
    def select_task(self, index):
        self.selected = index
        self.refresh()
    
    def refresh(self):
        for widget in self.tasks_frame.winfo_children():
            widget.destroy()
        
        for i, (text, done) in enumerate(self.tasks):
            bg = '#cce7f0' if i == self.selected else 'white'
            if done:
                bg = '#d4eaf1'
            
            frame = tk.Frame(self.tasks_frame, bg=bg, relief='solid', bd=1)
            frame.pack(fill='x', pady=3)
            
            label = tk.Label(
                frame,
                text=text,
                font=('Arial', 11),
                bg=bg,
                fg='#8cb3c4' if done else '#5a9bb5',
                anchor='w',
                justify='left',
                wraplength=400
            )
            label.pack(side='left', fill='x', expand=True, padx=10, pady=10)
            
            icon = '✔' if done else '○'
            status = tk.Label(
                frame,
                text=icon,
                font=('Arial', 14, 'bold'),
                bg=bg,
                fg='#7fb4c9'
            )
            status.pack(side='right', padx=10)
            
            frame.bind('<Button-1>', lambda e, idx=i: self.select_task(idx))
            label.bind('<Button-1>', lambda e, idx=i: self.select_task(idx))
            status.bind('<Button-1>', lambda e, idx=i: self.select_task(idx))
        
        completed = sum(1 for _, d in self.tasks if d)
        self.counter_label.config(text=f"Всего: {len(self.tasks)} | Выполнено: {completed}")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = TodoList()
    app.run()