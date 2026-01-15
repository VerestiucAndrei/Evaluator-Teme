import sys
import os
import tkinter as tk
from tkinter import filedialog, scrolledtext

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
backend_path = os.path.join(project_root, 'Backend')

if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from problems import Problems
from admin import AdminApp
from evaluate_problem import evaluate_problem

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("C++ Evaluator")
        self.root.geometry("1250x1000")
        
        self.backend = Problems()
        self.problem_options = []
        
        self._refresh_problems_list()
        self._create_ui()

    def _create_ui(self):
        # HEADER & ADMIN BUTTON 
        top_frame = tk.Frame(self.root)
        top_frame.pack(fill="x", padx=10, pady=5)
        
        btn_admin = tk.Button(top_frame, text="Admin Panel", font=("Arial", 9), bg="white", command=self._open_admin_panel)
        btn_admin.pack(side="right")

        # SELECTION AREA 
        selection_frame = tk.LabelFrame(self.root, text=" Selection ", padx=10, pady=10)
        selection_frame.pack(fill="x", padx=20, pady=5)

        # weight > 0 => the second column (index: 1) fills the empty space
        selection_frame.columnconfigure(1, weight=1)

        # PROBLEM SELECTION
        tk.Label(selection_frame, text="Problem:").grid(row=0, column=0, sticky="w", padx=(10, 5))
        
        self.problem_menu = tk.OptionMenu(selection_frame, self.selected_problem_var, *self.problem_options)
        self.problem_menu.grid(row=0, column=1, padx=(0, 10), pady=5, sticky="ew")
        
        # SOURCE FILE SELECTION
        tk.Label(selection_frame, text="Source Path (.cpp):").grid(row=1, column=0, sticky="e", padx=(10, 5))

        self.path_entry = tk.Entry(selection_frame)
        self.path_entry.grid(row=1, column=1, padx=(0, 10), pady=5, sticky="ew")

        # BROWSE BUTTON
        browse_btn = tk.Button(selection_frame, text="Browse...", command=self._browse_source)
        browse_btn.grid(row=1, column=2, padx=10, pady=5)

        # PROBLEM DETAILS
        self.selected_problem_var.trace_add("write", self._update_description_text)

        self.description_frame = tk.LabelFrame(self.root, text = " Problem description ", padx=10, pady=10)
        self.description_frame.pack(fill="both", padx=20, pady=10)

        self.description_txt = scrolledtext.ScrolledText(self.description_frame, height=20)
        self.description_txt.pack(fill="both", expand=True, padx=5, pady=5)

        self._update_description_text()

        # EVALUATE BUTTON 
        self.eval_button = tk.Button(self.root, text="EVALUATE", font=("Arial", 12, "bold"), height=2, command=self._handle_evaluation)
        self.eval_button.pack(fill="x", padx=20, pady=10)

        #  RESULTS 
        self.results_frame = tk.LabelFrame(self.root, text=" Results ", padx=10, pady=10)
        self.results_frame.pack(fill="both", expand=True, padx=20, pady=10)

        header = tk.Frame(self.results_frame)
        header.pack(fill="x")
        tk.Label(header, text="Test", width=10, font=("Arial", 10, "bold")).pack(side="left")
        tk.Label(header, text="Message", width=40, font=("Arial", 10, "bold"), anchor="w").pack(side="left")
        tk.Label(header, text="Score", width=10, font=("Arial", 10, "bold")).pack(side="left")
        self.score_label = tk.Label(header, text=f"Total Score:", width=10, font=("Arial", 10, "bold"))
        self.score_label.pack(side="right", fill='x', expand=True)

        self.rows_container = tk.Frame(self.results_frame)
        self.rows_container.pack(fill="both", expand=True)
    
    def _refresh_problems_list(self):
        self.backend._reload_data()

        self.problem_options = []
        for pb_id, pb_data in self.backend.data.items():
            display_text = f"{pb_id}: {pb_data['title']}"
            self.problem_options.append(display_text)

        if not self.problem_options:
            self.problem_options = ['No problem found!'] 
        else:
            # sorting by the id as an int, not as a string so we avoid things like "2" > "10"
            self.problem_options.sort(key=lambda x: int(x.split(':')[0]))

        # checking for the init
        if not hasattr(self, 'selected_problem_var'):
            self.selected_problem_var = tk.StringVar(self.root)
        
        # if current_selection is pointing to a non existing problem after the admin page closed we reset it to the first valid problem
        current_selection = self.selected_problem_var.get()
        if current_selection not in self.problem_options:
            self.selected_problem_var.set(self.problem_options[0])

        if hasattr(self, "problem_menu"):
            menu = self.problem_menu["menu"]
            menu.delete(0, "end") 
            
            for problem_display_string in self.problem_options:
                menu.add_command(label=problem_display_string, command=tk._setit(self.selected_problem_var, problem_display_string))

    # args is neccesary for the trace_add function      
    def _update_description_text(self, *args):
        selection = self.selected_problem_var.get() # the string from the selected problem menu

        try:
            pb_id = int(selection.split(':')[0]) # extracting the id from the string that has the form: "id: title" 
        except ValueError:
            return # in case there is no problem in the problem list

        text = self.backend.data[pb_id]['description'] 
        restrictions = self.backend.data[pb_id]['specs']
        input_ex, output_ex = self._get_test_example(pb_id)
        text = f"Description:\n\n{text}\n\nRestrictions and specifications:\n\n{restrictions}\n\nInput example:\n\n{input_ex}\n\nOutput example:\n\n{output_ex}"
        
        self.description_txt.config(state='normal') # unlocking writing 
        self.description_txt.delete('1.0', tk.END)
        self.description_txt.insert(tk.END, text)
        self.description_txt.config(state='disabled') # making the text read only

    def _get_test_example(self, pb_id):
        # finds a i/o pair to be used as an example in the problem description
        test_folder = os.path.join(backend_path, "tests_data", str(pb_id))

        input_text = "No input example."
        output_text = "No output example."

        if os.path.exists(test_folder):
            files = os.listdir(test_folder)
            valid_ids = []

            for f in files:
                if f.endswith('.in'):
                    name = f.replace('.in', '')
                    curr_id = int(name)
                    expected_out_path = os.path.join(test_folder, f"{name}.out")
                        
                    if os.path.exists(expected_out_path):
                        valid_ids.append(curr_id)
            
            if valid_ids:
                min_id = min(valid_ids)

                path_in = os.path.join(test_folder, f'{min_id}.in')
                path_out = os.path.join(test_folder, f'{min_id}.out')

                with open(path_in, 'r') as f:
                    input_text = f.read()
                
                with open(path_out, 'r') as f:
                    output_text = f.read()

        return input_text, output_text

    def _browse_source(self):
        filename = filedialog.askopenfilename(
            title="Select C++ Source File",
            filetypes=(("C++ Files", "*.cpp"), ("All Files", "*.*"))
        )
        
        if filename:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, filename)

    def _open_admin_panel(self):
        admin_window = tk.Toplevel(self.root)
        AdminApp(admin_window)

        self.root.wait_window(admin_window)
        self._refresh_problems_list()

    def _handle_evaluation(self):
        if self.selected_problem_var is None:
            return

        source_path = self.path_entry.get()
        if not source_path:
            return

        selected_problem = self.selected_problem_var.get()
        selected_problem_id = int(selected_problem.split(':')[0])
        results = evaluate_problem(
            self.backend,
            selected_problem_id,
            source_path
        )

        for widget in self.rows_container.winfo_children():
            widget.destroy()

        final_score = 0
        for t, m, s in results:
            final_score += s
            text_color = "green" if s else "red"

            row = tk.Frame(self.rows_container)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=t, width=10).pack(side="left")
            tk.Label(row, text=m, width=40, anchor="w", fg=text_color).pack(side="left")
            tk.Label(row, text=f"{s}p", width=10).pack(side="left")

        if final_score >= 99.9:
            final_score = 100

        if final_score <= 25:
            text_color = "red"
        elif final_score < 99.9:
            text_color = "yellow"
        else:
            text_color = "green"
        
        self.score_label.config(text=f"Total Score: {final_score:.2f}p", fg=text_color)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()  