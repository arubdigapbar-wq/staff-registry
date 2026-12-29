class Employee:
    def __init__(self, name, salary, years):
        if not name.strip():
            raise ValueError("Аты бос болмауы керек")
        self._name = name
        self._salary = salary
        self._years = years

    def __str__(self):
        return f"{self._name}: {self._salary} тг, өтілі {self._years} жыл"