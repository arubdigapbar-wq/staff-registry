class Employee:
    """Қызметкердің аты, жалақысы және еңбек өтілі."""
    def __init__(self, name, salary, years):
        if not name.strip():
            raise ValueError("Аты бос болмауы керек")
        self._name = name
        self._salary = salary
        self._years = years

    def __str__(self):
        return f"{self._name}: {self._salary} тг, өтілі {self._years} жыл"
    
    def bonus(self):
        if self._years >= 10:
            percent = 20
        elif self._years >= 5:
            percent = 10
        elif self._years >= 2:
            percent = 5
        else:
            percent = 0
        return self._salary * percent // 100