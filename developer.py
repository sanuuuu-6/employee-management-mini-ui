from employee import Employee

class Developer(Employee):
    def _init_(self,employee_id,name,email,programming_language):
        super()._init_(employee_id,name,email)
        self.programming_language = programming_language

    def display_details(self):
        details = super().display_details()
        details["programming_language"] = self.programming_language
        return details