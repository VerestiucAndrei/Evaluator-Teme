import os
import json

class Problems:
    def __init__(self) -> None:
        currentDir = os.path.dirname(__file__)
        self.filePath = os.path.join(currentDir, 'problems.json')

        self.deletedProblems = []
        self.lastId = 0

        if os.path.exists(self.filePath):
            with open(self.filePath, 'r') as file:
                self.data = json.load(file) 

                if not self.data:
                    self.data = {}
                    return
                
                self.lastId = max(pb['id'] for pb in self.data)
                self.data = {pb['id']: pb for pb in self.data} 
        else: 
            with open(self.filePath, 'w') as file:
                json.dump([], file)
                self.data = {}
                
    def getProblemById(self, id: int) -> dict:
        if not self.validId(id):
            raise ValueError()

        return self.data[id].copy()
    
    def addProblem(self, title: str, description: str, restrictionsAndSpecs: str, tests: list) -> None:        
        if not isinstance(title, str) or not title:
            raise ValueError('title entered in addProblem is not valid')
        
        if not isinstance(description, str) or not description:
            raise ValueError('description entered in addProblem is not valid')
        
        if not isinstance(restrictionsAndSpecs, str) or not restrictionsAndSpecs:
            raise ValueError('restrictionsAndSpecs entered in addProblem is not valid')

        if not isinstance(tests, list) or not tests:
            raise ValueError('tests entered in addProblem is not valid')
        
        newId = self.lastId + 1
        newProblem = {
            'id': newId,
            'title': title,
            'description': description,
            'restrictionsAndSpecifications': restrictionsAndSpecs,
            'tests': tests
        }

        self.data[newId] = newProblem
        self.lastId = newId
        self.updateProblemsFile()
        
    def deleteProblem(self, id: int) -> None:
        if not self.validId(id):
            raise ValueError('id entered in deleteProblem is not valid')
        
        deletedProblem = self.data.pop(id, None) 
        if (deletedProblem):
            self.deletedProblems.append(deletedProblem)

        self.updateProblemsFile()
    
    def recoverDeletedProblems(self):
        restoredProblems = {pb['id']: pb for pb in self.deletedProblems}
        self.data.update(restoredProblems)

        self.deletedProblems = []
        self.updateProblemsFile()

    def updateProblemsFile(self) -> None:
        with open(self.filePath, 'w') as file:
            problemsList = list(self.data.values())
            json.dump(problemsList, file, indent=4)            

    def validId(self, id: int) -> bool:
        return isinstance(id, int) and id >= 1 and id <= self.lastId

# problems = Problems()
# problems.addProblem('tit', 'desc', 'restr', [{'input': '1 2 3', 'output': '5 5 6'}])
# problems.deleteProblem(2)
# problems.recoverDeletedProblems()
