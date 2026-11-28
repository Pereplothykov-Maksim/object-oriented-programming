import pytest


class Employee:
    """Employee participating in many-to-many aggregation with Team."""

    def __init__(self, name: str, salary: float):
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.name = name
        self.salary = salary
        self._teams: list["Team"] = []

    @property
    def teams(self) -> tuple["Team", ...]:
        return tuple(self._teams)

    def _link_team(self, team: "Team") -> None:
        if team not in self._teams:
            self._teams.append(team)

    def _unlink_team(self, team: "Team") -> None:
        if team in self._teams:
            self._teams.remove(team)


class Team:
    """Team aggregating Employee objects (many-to-many aggregation)."""

    def __init__(self, name: str):
        self.name = name
        self._members: list[Employee] = []

    @property
    def members(self) -> tuple[Employee, ...]:
        return tuple(self._members)

    def add_member(self, emp: Employee) -> None:
        if emp not in self._members:
            self._members.append(emp)
            emp._link_team(self)

    def remove_member(self, emp: Employee) -> None:
        if emp in self._members:
            self._members.remove(emp)
            emp._unlink_team(self)

    def total_salary(self) -> float:
        return sum(e.salary for e in self._members)


if __name__ == "__main__":
    alice = Employee("Alice", 3000)
    bob = Employee("Bob", 2500)
    backend = Team("Backend")
    devops = Team("DevOps")

    backend.add_member(alice)
    backend.add_member(bob)
    devops.add_member(alice)

    print(f"Backend salary: {backend.total_salary()}, Alice teams: {[t.name for t in alice.teams]}")


def test_many_to_many_sync():
    e1 = Employee("A", 1000)
    e2 = Employee("B", 2000)
    t1, t2 = Team("T1"), Team("T2")
    t1.add_member(e1)
    t1.add_member(e2)
    t2.add_member(e1)
    assert t1.total_salary() == 3000
    assert e1.teams == (t1, t2)
    t1.remove_member(e1)
    assert e1.teams == (t2,) and t1.members == (e2,)


def test_empty_team_and_duplicates():
    e = Employee("A", 500)
    t = Team("Empty")
    assert t.total_salary() == 0
    t.add_member(e)
    t.add_member(e)
    assert len(t.members) == 1


def test_invalid_salary():
    with pytest.raises(ValueError):
        Employee("Bad", -100)
