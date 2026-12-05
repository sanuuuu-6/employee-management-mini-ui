from developer import Developer

class Manager(Developer):
    def _init_(self,employee_id,name,email,programming_language,team_size):
        super()._init_(employee_id,name,email,programming_language)
        self.team_size = team_size
        

    def display_details(self):
        details = super().display_details()
        details["team_size"] = self.team_size
        return details