class EmployeeProfile:
    def __init__(self):
        self.personal_info = None
        self.contact_info = None
        self.role = None
        self.department = None
        self.permissions = []
        self.certifications = []
        self.employment_date = None

    def __str__(self):
        return (f" Профиль Сотрудника\n"
                f"Личные данные: {self.personal_info}\n"
                f"Контакты: {self.contact_info}\n"
                f"Роль: {self.role}\n"
                f"Отдел: {self.department}\n"
                f"Доступы: {', '.join(self.permissions)}\n"
                f"Сертификаты: {', '.join(self.certifications)}\n"
                f"---------------------")


#Строитель
class ProfileBuilder:
    def __init__(self): self.profile = EmployeeProfile()

    def set_personal_info(self, name, surname, birth_date):
        self.profile.personal_info = f"{name} {surname}, д.р. {birth_date}"
        return self

    def set_contact_info(self, email, phone):
        self.profile.contact_info = f"Email: {email}, Тел: {phone}"
        return self

    def set_role(self, role):
        self.profile.role = role
        return self

    def assign_department(self, department):
        self.profile.department = department
        return self

    def grant_permissions(self, permission_list):
        self.profile.permissions.extend(permission_list)
        return self

    def add_certifications(self, certificates):
        self.profile.certifications.extend(certificates)
        return self

    def get_result(self):
        result = self.profile
        self.profile = EmployeeProfile()
        return result



class ProfileDirector:
    def __init__(self, builder): self.builder = builder

    def build_manager_profile(self, name, surname):
        self.builder.set_personal_info(name, surname, "01.01.1985")
        self.builder.set_contact_info(f"{surname.lower()}@company.com", "777-0101")
        self.builder.set_role("Manager")
        self.builder.assign_department("Sales")
        self.builder.grant_permissions(["ReportAccess", "UserManagement"])


    def build_developer_profile(self, name, surname):
        self.builder.set_personal_info(name, surname, "15.05.1995")
        self.builder.set_contact_info(f"{surname.lower()}@dev.com", "777-0202")
        self.builder.set_role("Developer")
        self.builder.assign_department("IT")
        self.builder.grant_permissions(["GitAccess", "ServerAccess", "Jira"])
        self.builder.add_certifications(["Python Pro Max", "AWS Basic"])




if __name__ == "__main__":
    builder = ProfileBuilder()

    builder.set_personal_info("Ибрахим", "Маликов", "01.01.2001")
    builder.set_contact_info("IBro@gmail.com", "87012345678")
    builder.set_role("Intern")
    builder.assign_department("Marketing")
    builder.grant_permissions(["ReadDocs"])

    custom_profile = builder.get_result()
    print(custom_profile)

    director = ProfileDirector(builder)

    print("\nСоздание профиля Разработчика по шаблону")
    director.build_developer_profile("Иван", "Грозный")
    dev_profile = builder.get_result()
    print(dev_profile)

    print("\nСоздание профиля Менеджера по шаблону...")
    director.build_manager_profile("Мырқымбай", "Пәленшеев")
    manager_profile = builder.get_result()
    print(manager_profile)