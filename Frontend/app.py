import sys
import os
import tkinter as tk
from tkinter import filedialog, messagebox

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
backend_path = os.path.join(project_root, 'Backend')

if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from problems import Problems
from admin import AdminApp

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("C++ Evaluator")
        self.root.geometry("700x550")
        
        self.backend = Problems()
        self.problem_options = []
        
        # datele pentru meniu
        for pb_id, pb_data in self.backend.data.items():
            display_text = f"{pb_id}: {pb_data.get('title', 'No Title')}"
            self.problem_options.append(display_text)

        if not self.problem_options:
            self.problem_options = ['No problem found!']

        self.selected_problem_var = tk.StringVar(root)
        self.selected_problem_var.set(self.problem_options[0])

        self._create_ui()

    def _create_ui(self):
        # HEADER & ADMIN BUTTON 
        top_frame = tk.Frame(self.root)
        top_frame.pack(fill="x", padx=10, pady=5)
        
        btn_admin = tk.Button(top_frame, text="Admin Panel", font=("Arial", 9), 
                              bg="#e0e0e0", command=self._open_admin_panel)
        btn_admin.pack(side="right")

        # --- 2. SELECTION AREA ---
        selection_frame = tk.LabelFrame(self.root, text=" Selection ", padx=10, pady=10)
        selection_frame.pack(fill="x", padx=20, pady=5)

        selection_frame.columnconfigure(1, weight=1)

        # Problem Row
        tk.Label(selection_frame, text="Problem:").grid(row=0, column=0, sticky="e", padx=(10, 5))
        
        self.problem_menu = tk.OptionMenu(selection_frame, self.selected_problem_var, *self.problem_options)
        self.problem_menu.grid(row=0, column=1, padx=(0, 10), pady=5, sticky="ew")
        
        # Source File Row
        tk.Label(selection_frame, text="Source Path (.cpp):").grid(row=1, column=0, sticky="e", padx=(10, 5))

        self.path_entry = tk.Entry(selection_frame)
        self.path_entry.grid(row=1, column=1, padx=(0, 10), pady=5, sticky="ew")

        # Butonul Browse
        browse_btn = tk.Button(selection_frame, text="Browse...", command=self._browse_source)
        browse_btn.grid(row=1, column=2, padx=10, pady=5)

        # --- 3. EVALUATE BUTTON ---
        self.eval_button = tk.Button(self.root, text="EVALUATE", font=("Arial", 12, "bold"), 
                                     height=2, command=self._handle_evaluation)
        self.eval_button.pack(fill="x", padx=20, pady=10)

        # --- 4. RESULTS AREA ---
        self.results_frame = tk.LabelFrame(self.root, text=" Results ", padx=10, pady=10)
        self.results_frame.pack(fill="both", expand=True, padx=20, pady=10)

        header = tk.Frame(self.results_frame)
        header.pack(fill="x")
        tk.Label(header, text="Test", width=10, font=("Arial", 10, "bold")).pack(side="left")
        tk.Label(header, text="Message", width=40, font=("Arial", 10, "bold"), anchor="w").pack(side="left")
        tk.Label(header, text="Score", width=10, font=("Arial", 10, "bold")).pack(side="left")

        self.rows_container = tk.Frame(self.results_frame)
        self.rows_container.pack(fill="both", expand=True)

    def _browse_source(self):
        filename = filedialog.askopenfilename(
            title="Select C++ Source File",
            filetypes=(("C++ Files", "*.cpp"), ("All Files", "*.*"))
        )
        
        if filename:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, filename)

    def _open_admin_panel(self):
        """Deschide direct fereastra de admin."""
        admin_window = tk.Toplevel(self.root)
        AdminApp(admin_window)

    def _handle_evaluation(self):
        for widget in self.rows_container.winfo_children():
            widget.destroy()

        dummy_results = [("Test 1", "Implementation Pending...", "0p")]
        for t, m, s in dummy_results:
            row = tk.Frame(self.rows_container)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=t, width=10).pack(side="left")
            tk.Label(row, text=m, width=40, anchor="w").pack(side="left")
            tk.Label(row, text=s, width=10).pack(side="left")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()