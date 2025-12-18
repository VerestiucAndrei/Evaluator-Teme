import os
import json

class Problems:
    def __init__(self) -> None:
        absolute_path = os.path.abspath(__file__)
        current_dir = os.path.dirname(absolute_path)
        self.active_path = os.path.join(current_dir, 'problems.json')
        self.archived_path = os.path.join(current_dir, 'archived_problems.json')

        self.data = self._load_data(self.active_path)
        self.archived_data = self._load_data(self.archived_path)

        active_ids = list(self.data.keys())
        archived_ids = list(self.archived_data.keys())
        all_ids = active_ids + archived_ids
        
        if all_ids:
            self.last_id = max(all_ids)
        else:
            self.last_id = 0
    
    def _load_data(self, filepath: str) -> dict:
        if not os.path.exists(filepath):
            with open(filepath, 'w') as file:
                json.dump([], file)
            return {}

        with open(filepath, 'r') as file:
            try:
                raw_list = json.load(file)
            except json.JSONDecodeError:
                return {}
                
            if not raw_list:
                return {}

            return {pb['id']: pb for pb in raw_list}

    def _save_to_file(self, data_dict: dict, filepath: str) -> None:
        with open(filepath, 'w') as file:
            json.dump(list(data_dict.values()), file, indent=4)

    def get_problem_by_id(self, id: int) -> dict:
        if not self.valid_id(id):
            raise ValueError()

        return self.data[id].copy()
    
    def add_problem(self, title: str, description: str, restrictions_and_specs: str, tests: list) -> None:        
        if not isinstance(title, str) or not title:
            raise ValueError('title entered in add_problem is not valid')
        
        if not isinstance(description, str) or not description:
            raise ValueError('description entered in add_problem is not valid')
        
        if not isinstance(restrictions_and_specs, str) or not restrictions_and_specs:
            raise ValueError('restrictions_and_specs entered in add_problem is not valid')

        if not isinstance(tests, list) or not tests:
            raise ValueError('tests entered in add_problem is not valid')
        
        new_id = self.last_id + 1
        
        new_problem = {
            'id': new_id,
            'title': title,
            'description': description,
            'restrictionsAndSpecifications': restrictions_and_specs,
            'tests': tests
        }

        self.data[new_id] = new_problem
        self.last_id = new_id
        self._save_to_file(self.data, self.active_path)
        
    def delete_problem(self, id: int) -> None:
        if not self.valid_id(id):
            raise ValueError('id entered in delete_problem is not valid')
        
        deleted_problem = self.archived_data.pop(id, None) 
        if deleted_problem:
            self._save_to_file(self.archived_data, self.archived_path)
    
    def archive_problem(self, id: int) -> None:
        if not self.valid_id(id):
            raise ValueError('id entered in archive_problem is not valid')
        
        archived_problem = self.data.pop(id, None)
        if not archived_problem: 
            return 

        self.archived_data[id] = archived_problem
        self._save_to_file(self.data, self.active_path)
        self._save_to_file(self.archived_data, self.archived_path)

    def unarchive_problem(self, id: int) -> None:
        if not isinstance(id, int) or id < 1:
            raise ValueError('id entered in unarchive_problem is not valid')
    
        searched_problem = self.archived_data.pop(id, None)

        if searched_problem is None:
            raise ValueError('the archived problem was not found')
        
        self.data[id] = searched_problem
        self._save_to_file(self.data, self.active_path)
        self._save_to_file(self.archived_data, self.archived_path)
        
    def valid_id(self, id: int) -> bool:
        return isinstance(id, int) and id >= 1 and id <= self.last_id

problems = Problems()
# problems.add_problem('tit', 'desc', 'restr', [{'input': '1 2 3', 'output': '5 5 6'}])
# problems.archive_problem(2)
# problems.delete_problem(2)
