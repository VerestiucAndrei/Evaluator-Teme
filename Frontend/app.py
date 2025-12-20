import sys
import os
import tkinter as tk

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
backend_path = os.path.join(project_root, 'Backend')

if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from problems import Problems

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("C++ Evaluator")
        self.root.geometry("700x550")
        
        self.backend = Problems()
        self._create_ui()

    def _create_ui(self):
        selection_frame = tk.LabelFrame(self.root, text=" Selection ", padx=10, pady=10)
        selection_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(selection_frame, text="Problem:").grid(row=0, column=0, sticky="w")
        tk.Label(selection_frame, text="Source Path (.cpp):").grid(row=1, column=0, sticky="w")

        #TODO: sa adaug comanda pentru buton
        self.eval_button = tk.Button(self.root, text="EVALUATE", font=("Arial", 12, "bold"), height=2)
        self.eval_button.pack(fill="x", padx=20, pady=5)

        self.results_frame = tk.LabelFrame(self.root, text=" Results ", padx=10, pady=10)
        self.results_frame.pack(fill="both", expand=True, padx=20, pady=10)

        header = tk.Frame(self.results_frame)
        header.pack(fill="x")
        tk.Label(header, text="Test", width=10, font=("Arial", 10, "bold")).pack(side="left")
        tk.Label(header, text="Message", width=40, font=("Arial", 10, "bold"), anchor="w").pack(side="left")
        tk.Label(header, text="Score", width=10, font=("Arial", 10, "bold")).pack(side="left")

root = tk.Tk()
app = App(root)
app.root.mainloop()