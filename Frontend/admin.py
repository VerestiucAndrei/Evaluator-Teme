import sys
import os
import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
backend_path = os.path.join(project_root, 'Backend')

if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from problems import Problems

class AdminApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Admin Panel - C++ Evaluator")
        self.root.geometry("800x600")
        
        self.backend = Problems()
        
        self._create_layout()
        self._refresh_problem_list()

    def _create_layout(self):
        # TOOLBAR 
        toolbar = tk.Frame(self.root, pady=10, padx=10)
        toolbar.pack(fill="x")

        # BACK BUTTON
        btn_back = tk.Button(toolbar, text="Back to Evaluation", command=self.root.destroy)
        btn_back.pack(side="left", padx=10)

        # ADD BUTTON
        btn_add = tk.Button(toolbar, text="+ Add New Problem", font=("Arial", 11, "bold"), 
                            command=self._open_add_window)
        btn_add.pack(side="left", padx=5)

        # ARCHIVE BUTTON
        btn_archive = tk.Button(toolbar, text="View Archived Problems", font=("Arial", 11), 
                                command=self._open_archive_window)
        btn_archive.pack(side="right", padx=5)

        # HEADER
        header_frame = tk.Frame(self.root, padx=20, pady=5)
        header_frame.pack(fill="x")
        
        tk.Label(header_frame, text="ID", width=5, font=("Arial", 10, "bold"), anchor="w").pack(side="left")
        tk.Label(header_frame, text="Title", width=40, font=("Arial", 10, "bold"), anchor="w").pack(side="left")

        tk.Frame(self.root, height=2, bd=1, relief="sunken").pack(fill="x", padx=10)

        # PROBLEMS LIST
        self.canvas = tk.Canvas(self.root)
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>", # configure means that the function will execute at the event of adding/removing a widget
            # bbox - bounding box - it bounds the scrollable section so all the widgets will fit perfectly
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")) 
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        self.scrollbar.pack(side="right", fill="y")

    def _refresh_problem_list(self):
        """Reincarca lista de probleme active."""
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        active_problems = self.backend.data

        if not active_problems:
            tk.Label(self.scrollable_frame, text="No active problems found.", fg="gray", pady=20).pack()
            return

        for pb_id, pb_data in active_problems.items():
            self._create_row(pb_id, pb_data)

    def _create_row(self, pb_id, pb_data):
        row_frame = tk.Frame(self.scrollable_frame, pady=5, bd=1, relief="solid")
        row_frame.pack(fill="x", pady=2, padx=5)

        tk.Label(row_frame, text=str(pb_id), width=5, anchor="w").pack(side="left", padx=5)
        
        title = pb_data.get('title', 'No Title')
        tk.Label(row_frame, text=title, width=40, anchor="w", font=("Arial", 11)).pack(side="left")

        actions_frame = tk.Frame(row_frame)
        actions_frame.pack(side="right", padx=5)

        btn_edit = tk.Button(actions_frame, text="Edit", width=8, command=lambda id=pb_id: self._edit_problem(id))
        btn_edit.pack(side="left", padx=2)

        btn_archive = tk.Button(actions_frame, text="Archive", width=8,
                                command=lambda id=pb_id: self._archive_problem(id))
        btn_archive.pack(side="left", padx=2)

    # MAIN PAGE
    def _archive_problem(self, prob_id):
        confirm = messagebox.askyesno("Confirm Archive", f"Are you sure you want to archive problem {prob_id}?")
        if confirm:
            try:
                self.backend.archive_problem(prob_id)
                self._refresh_problem_list() 
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def _edit_problem(self, prob_id):
        edit_pb_win = tk.Toplevel(self.root)
        edit_pb_win.title("Edit problem")
        edit_pb_win.geometry("700x500")

        problem = self.backend.data[prob_id]

        tk.Label(edit_pb_win, text="Title:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        entry_title = tk.Entry(edit_pb_win, width=50)
        entry_title.insert(0, problem['title'])
        entry_title.pack(anchor="nw", padx=20, pady=5)

        tk.Label(edit_pb_win, text="Description:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        text_desc = scrolledtext.ScrolledText(edit_pb_win, height=7)
        text_desc.insert(tk.END, problem['description'])
        text_desc.pack(fill="x", padx=20, pady=5)

        tk.Label(edit_pb_win, text="Restrictions / Specifications:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        text_specs = scrolledtext.ScrolledText(edit_pb_win, height=5)
        text_specs.insert(tk.END, problem['specs'])
        text_specs.pack(fill="x", padx=20, pady=5)

    def _open_archive_window(self):
        archive_win = tk.Toplevel(self.root)
        archive_win.title("Archived Problems")
        archive_win.geometry("700x500")

        tk.Label(archive_win, text="Archived Problems Repository", font=("Arial", 14, "bold"), pady=10).pack()

        # Scrollable canvas for the archive
        canvas = tk.Canvas(archive_win)
        scrollbar = tk.Scrollbar(archive_win, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas)

        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        scrollbar.pack(side="right", fill="y")

        def refresh_archive_ui():
            # cleaning the problems canvas
            for w in scroll_frame.winfo_children():
                w.destroy()
            
            archived = self.backend.archived_data
            if not archived:
                tk.Label(scroll_frame, text="Archive is empty.", fg="gray").pack(pady=20)
                return

            for pb_id, pb_data in archived.items():
                row = tk.Frame(scroll_frame, pady=5, bd=1, relief="solid")
                row.pack(fill="x", pady=2, padx=5)

                tk.Label(row, text=str(pb_id), width=5).pack(side="left")
                tk.Label(row, text=pb_data.get('title', 'No Title'), width=30, anchor="w").pack(side="left")

                # ARCHIVE ACTIONS BUTTONS
                btn_frame = tk.Frame(row)
                btn_frame.pack(side="right")

                btn_restore = tk.Button(btn_frame, text="Restore", fg="blue", command=lambda pid=pb_id: restore_problem(pid))
                btn_restore.pack(side="left", padx=2)

                # DELETE
                btn_delete = tk.Button(btn_frame, text="Delete Forever", fg="red",
                                       command=lambda pid=pb_id: delete_forever(pid))
                btn_delete.pack(side="left", padx=2)

        def restore_problem(pb_id):
            try:
                self.backend.unarchive_problem(pb_id) 
                refresh_archive_ui()       
                self._refresh_problem_list() 
            except Exception as e:
                messagebox.showerror("Error", str(e))

        def delete_forever(pb_id):
            if messagebox.askyesno("Delete Forever", "This will permanently delete the problem and ALL its files.\nAre you sure?"):
                try:
                    self.backend.delete_problem(pb_id)
                    refresh_archive_ui()
                except Exception as e:
                    messagebox.showerror("Error", str(e))

        # Initial Load
        refresh_archive_ui()

    def _open_add_window(self):
        add_win = tk.Toplevel(self.root)
        add_win.title("Add New Problem")
        add_win.geometry("600x700")

        self.temp_test_files = []
        self.temp_checker_path = None

        # Form
        tk.Label(add_win, text="Problem Title:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        entry_title = tk.Entry(add_win, width=50)
        entry_title.pack(fill="x", padx=20, pady=5)

        tk.Label(add_win, text="Description:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        text_desc = scrolledtext.ScrolledText(add_win, height=5)
        text_desc.pack(fill="x", padx=20, pady=5)

        tk.Label(add_win, text="Restrictions / Specifications:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        text_specs = scrolledtext.ScrolledText(add_win, height=3)
        text_specs.pack(fill="x", padx=20, pady=5)

        tk.Label(add_win, text="Test Files (.in and .out):", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        
        tests_frame = tk.Frame(add_win)
        tests_frame.pack(fill="x", padx=20, pady=5)
        
        lbl_tests_status = tk.Label(tests_frame, text="No files selected", fg="gray")
        lbl_tests_status.pack(side="left", padx=10)

        def select_tests():
            files = filedialog.askopenfilenames(title="Select Test Files", filetypes=[("Test Files", "*.in *.out")])
            if files:
                self.temp_test_files = list(files)
                lbl_tests_status.config(text=f"{len(files)} files selected", fg="green")

        btn_select_tests = tk.Button(tests_frame, text="Select Files...", command=select_tests)
        btn_select_tests.pack(side="right")

        tk.Label(add_win, text="Checker Script (.py) [Optional]:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(10, 0))
        
        checker_frame = tk.Frame(add_win)
        checker_frame.pack(fill="x", padx=20, pady=5)

        lbl_checker_status = tk.Label(checker_frame, text="Default checker will be used", fg="gray")
        lbl_checker_status.pack(side="left", padx=10)

        def select_checker():
            f = filedialog.askopenfilename(title="Select Checker Script", filetypes=[("Python", "*.py")])
            if f:
                self.temp_checker_path = f
                lbl_checker_status.config(text=os.path.basename(f), fg="blue")

        btn_select_checker = tk.Button(checker_frame, text="Select Script...", command=select_checker)
        btn_select_checker.pack(side="right")

        def save_problem():
            title = entry_title.get().strip()
            desc = text_desc.get("1.0", tk.END).strip()
            specs = text_specs.get("1.0", tk.END).strip()

            if not title:
                messagebox.showerror("Error", "Title is required!")
                return
            
            if not self.temp_test_files:
                messagebox.showerror("Error", "Please select at least one .in/.out file!")
                return

            try:
                self.backend.add_problem(
                    title=title,
                    description=desc,
                    specs=specs,
                    test_file_paths=self.temp_test_files,
                    checker_source_path=self.temp_checker_path
                )
                
                messagebox.showinfo("Success", "Problem added successfully!")
                add_win.destroy()
                self._refresh_problem_list()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add problem:\n{str(e)}")

        btn_save = tk.Button(add_win, text="SAVE PROBLEM", font=("Arial", 12, "bold"), command=save_problem)
        btn_save.pack(fill="x", padx=50, pady=30)

if __name__ == "__main__":
    root = tk.Tk()
    app = AdminApp(root)
    root.mainloop()