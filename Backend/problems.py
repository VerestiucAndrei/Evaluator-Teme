import os
import json
import shutil

class Problems:
    def __init__(self) -> None:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.active_path = os.path.join(current_dir, 'problems.json')
        self.archived_path = os.path.join(current_dir, 'archived_problems.json')
        self.tests_base_dir = os.path.join(current_dir, 'tests_data')

        if not os.path.exists(self.tests_base_dir):
            os.makedirs(self.tests_base_dir)

        self.data = self._load_json(self.active_path)
        self.archived_data = self._load_json(self.archived_path)

        all_ids = list(self.data.keys()) + list(self.archived_data.keys())
        self.last_id = max(all_ids) if all_ids else 0

    def _load_json(self, filepath: str) -> dict:
        if not os.path.exists(filepath):
            with open(filepath, 'w') as f:
                json.dump([], f)
            return {}
        
        with open(filepath, 'r') as f:
            raw_list = json.load(f)
            problems_dict = {pb['id']: pb for pb in raw_list}
            
        return problems_dict

    def _save_json(self, data_dict: dict, filepath: str) -> None:
        with open(filepath, 'w') as f:
            json.dump(list(data_dict.values()), f, indent=4)

    def add_problem(self, title: str, description: str, specs: str, test_file_paths: list, checker_source_path: str = None) -> None:
        new_id = self.last_id + 1
        prob_dir = os.path.join(self.tests_base_dir, str(new_id))
        os.makedirs(prob_dir, exist_ok=True)

        checker_filename = None
        if checker_source_path and os.path.exists(checker_source_path):
            checker_filename = "checker.py"
            shutil.copy2(checker_source_path, os.path.join(prob_dir, checker_filename))

        in_files = sorted([p for p in test_file_paths if p.endswith('.in')])
        out_files = sorted([p for p in test_file_paths if p.endswith('.out')])
        
        test_count = 0
        for in_path in in_files:
            base_name = os.path.basename(in_path).replace('.in', '')
            # matching .out file
            matching_out = next((p for p in out_files if os.path.basename(p) == f"{base_name}.out"), None)
            
            if matching_out:
                test_count += 1
                shutil.copy2(in_path, os.path.join(prob_dir, f"{test_count}.in"))
                shutil.copy2(matching_out, os.path.join(prob_dir, f"{test_count}.out"))

        new_problem = {
            'id': new_id,
            'title': title,
            'description': description,
            'specs': specs,
            'checker_script': checker_filename,
            'test_count': test_count
        }

        self.data[new_id] = new_problem
        self.last_id = new_id
        self._save_json(self.data, self.active_path)

    def get_problem_by_id(self, prob_id: int) -> dict:
        if prob_id not in self.data:
            raise ValueError("Problem not found")
        
        problem = self.data[prob_id].copy()
        prob_dir = os.path.join(self.tests_base_dir, str(prob_id))
        
        if problem.get('checker_script'):
            problem['checker_full_path'] = os.path.join(prob_dir, problem['checker_script'])
        
        # load tests paths for the evaluator
        tests = []
        for i in range(1, problem['test_count'] + 1):
            tests.append({
                'input': os.path.join(prob_dir, f"{i}.in"),
                'output': os.path.join(prob_dir, f"{i}.out")
            })
        problem['tests'] = tests
        return problem

    def delete_problem(self, prob_id: int) -> None:
        if prob_id in self.archived_data:
            self.archived_data.pop(prob_id)
            self._save_json(self.archived_data, self.archived_path)

            problem_file = os.path.join(self.tests_base_dir, str(prob_id))
            shutil.rmtree(problem_file, ignore_errors=True)
        else:
            raise ValueError("Only archived problems can be deleted")

    def archive_problem(self, prob_id: int) -> None:
        if prob_id in self.data:
            pb = self.data.pop(prob_id)
            self.archived_data[prob_id] = pb
            self._save_json(self.data, self.active_path)
            self._save_json(self.archived_data, self.archived_path)
    
    def unarchive_problem(self, prob_id: int) -> None:
        """Muta o problema din arhiva inapoi in lista activa."""
        if prob_id in self.archived_data:
            # Mutam datele
            pb = self.archived_data.pop(prob_id)
            self.data[prob_id] = pb
            
            # Salvam ambele fisiere JSON
            self._save_json(self.data, self.active_path)
            self._save_json(self.archived_data, self.archived_path)
        else:
            raise ValueError("Problem not found in archive")

    def valid_id(self, prob_id: int) -> bool:
        return prob_id in self.data or prob_id in self.archived_data