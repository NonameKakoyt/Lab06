from __future__ import annotations
import sys


# Задание 1


class DraftComputer:
    components: list[str] = []

    def __init__(self, name):
        self.name = name


class DraftComputerFixed:
    components: list[str]

    def __init__(self, name):
        self.name = name
        self.components = []


def run_preparation_experiment() -> None:
    print("=== DraftComputer (было) ===")
    first = DraftComputer("Учебный ПК")
    second = DraftComputer("Сервер")
    first.components.append("SSD")
    print(first.components)
    print(second.components)
    print(first.components is second.components)

    print("\n=== DraftComputerFixed (стало) ===")
    first_fixed = DraftComputerFixed("Учебный ПК")
    second_fixed = DraftComputerFixed("Сервер")
    first_fixed.components.append("SSD")
    print(first_fixed.components)
    print(second_fixed.components)
    print(first_fixed.components is second_fixed.components)

    print("\n=== alias ===")
    alias = first_fixed
    alias.components.append("CCD")
    print(first_fixed.components)
    print(second_fixed.components)
    print(alias is first_fixed)


# Задание 2


class DraftComputerPractice:
    def __init__(self, name):
        self.name = name
        self.components: list[str] = []

    def add_component(self, component):
        self.components.append(component)


def run_practice() -> None:
    print("\n=== Практикум: наблюдение 1 ===")
    one = DraftComputerPractice("Учебный ПК")
    one.add_component("SSD")
    two = DraftComputerPractice("Сервер")
    DraftComputerPractice.add_component(two, "SSD")
    print(one.components)
    print(two.components)

    print("\n=== Практикум: наблюдение 2 ===")
    print(one.__dict__)
    two.room = "202"  # type: ignore[attr-defined]
    print(two.__dict__)
    print(one.__dict__)

    print("\n=== Практикум: наблюдение 3 ===")
    saved = one.components
    one.add_component("CCD")
    print(saved)


# Задания 3-5


class Computer:
    def __init__(self, name: str, memory_gb: int) -> None:
        if not isinstance(name, str):
            raise TypeError("name должно быть строкой")
        clean_name = name.strip()
        if clean_name == "":
            raise ValueError("name не может быть пустым")

        if isinstance(memory_gb, bool) or not isinstance(memory_gb, int):
            raise TypeError("memory_gb должно быть int")
        if memory_gb <= 0:
            raise ValueError("memory_gb должно быть > 0")

        self.name: str = clean_name
        self._memory_gb: int = memory_gb
        self._components: list[str] = []

    @property
    def memory_gb(self) -> int:
        return self._memory_gb

    @memory_gb.setter
    def memory_gb(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("memory_gb должно быть int")
        if value <= 0:
            raise ValueError("memory_gb должно быть > 0")
        self._memory_gb = value

    @property
    def components(self) -> tuple[str, ...]:
        return tuple(self._components)

    def __getitem__(self, index: int) -> str:
        if isinstance(index, bool) or not isinstance(index, int):
            raise TypeError("index должно быть int")
        return self._components[index]

    def __len__(self) -> int:
        return len(self._components)

    def add_component(self, component: str) -> None:
        if not isinstance(component, str):
            raise TypeError("component должно быть str")
        clean_component = component.strip()
        if clean_component == "":
            raise ValueError("component не может быть пустым")
        self._components.append(clean_component)

    def add_unique_component(self, component: str) -> bool:
        if not isinstance(component, str):
            raise TypeError("component должно быть str")
        clean_component = component.strip()
        if clean_component == "":
            raise ValueError("component не может быть пустым")

        if clean_component in self._components:
            return False

        self._components.append(clean_component)
        return True

    def upgrade_memory(self, additional_gb: int) -> None:
        if isinstance(additional_gb, bool) or not isinstance(additional_gb, int):
            raise TypeError("additional_gb должно быть int")
        if additional_gb <= 0:
            raise ValueError("additional_gb должно быть > 0")
        self.memory_gb = self._memory_gb + additional_gb

    def __str__(self) -> str:
        return f"{self.name}: {self._memory_gb} ГБ, компонентов: {len(self._components)}"


# Задание 6


def test_create_and_normalize() -> None:
    pc = Computer(" Учебный ПК ", 16)
    assert pc.name == "Учебный ПК"
    assert pc.memory_gb == 16
    assert pc.components == ()
    assert len(pc) == 0


def test_instance_independence() -> None:
    pc1 = Computer("ПК1", 16)
    pc2 = Computer("ПК2", 32)
    pc1.add_component("SSD")
    assert pc1.components == ("SSD",)
    assert pc2.components == ()
    pc2.add_component("GPU")
    assert pc1.components == ("SSD",)
    assert pc2.components == ("GPU",)


def test_add_and_snapshot() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    pc.add_component("SSD")
    pc.add_component(" GPU ")
    saved = pc.components
    assert saved == ("SSD", "SSD", "GPU")
    pc.add_component("Wi-Fi")
    assert saved == ("SSD", "SSD", "GPU")
    assert pc.components == ("SSD", "SSD", "GPU", "Wi-Fi")


def test_str_len_getitem() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    pc.add_component("GPU")
    assert str(pc) == "ПК: 16 ГБ, компонентов: 2"
    assert len(pc) == 2
    assert pc[0] == "SSD"
    assert pc[-1] == "GPU"
    try:
        pc[2]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError")
    empty_pc = Computer("Пустой", 8)
    try:
        empty_pc[0]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError")


def test_memory_setter_valid() -> None:
    pc = Computer("ПК", 8)
    pc.memory_gb = 32
    assert pc.memory_gb == 32


def test_memory_invalid() -> None:
    pc = Computer("ПК", 16)
    for bad_value in (0, -5):
        try:
            pc.memory_gb = bad_value
        except ValueError:
            pass
        else:
            raise AssertionError("Ожидалось исключение ValueError")
        assert pc.memory_gb == 16
    for bad_value in ("32", True):
        try:
            pc.memory_gb = bad_value
        except TypeError:
            pass
        else:
            raise AssertionError("Ожидалось исключение TypeError")
        assert pc.memory_gb == 16

    try:
        Computer("ПК", 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        Computer("ПК", -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        Computer("ПК", True)
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")
    try:
        Computer("ПК", "16")
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")


def test_invalid_strings() -> None:
    for bad_name in ("", "    "):
        try:
            Computer(bad_name, 16)
        except ValueError:
            pass
        else:
            raise AssertionError("Ожидалось исключение ValueError")
    try:
        Computer(123, 16)
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")

    pc = Computer("ПК", 16)
    try:
        pc.add_component("")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        pc.add_component("    ")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        pc.add_component(123)
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")
    assert pc.components == ()


def test_components_readonly() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    try:
        pc.components = ("GPU",)  # type: ignore[misc]
    except AttributeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение AttributeError")
    assert pc.components == ("SSD",)


def test_add_unique_component_main() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    pc.add_component("GPU")
    assert pc.add_unique_component("SSD") is False
    assert pc.components == ("SSD", "GPU")
    assert pc.add_unique_component("Wi-Fi") is True
    assert pc.components == ("SSD", "GPU", "Wi-Fi")
    assert pc.add_unique_component("Wi-Fi") is False
    assert pc.components == ("SSD", "GPU", "Wi-Fi")
    assert pc.add_unique_component("SSD") is False
    assert pc.components == ("SSD", "GPU", "Wi-Fi")
    assert pc.add_unique_component(" Wi-Fi ") is False
    assert pc.components == ("SSD", "GPU", "Wi-Fi")


def test_add_unique_component_edge() -> None:
    pc = Computer("ПК", 16)
    assert pc.add_unique_component("SSD") is True
    assert pc.components == ("SSD",)

    empty_pc = Computer("Пустой", 8)
    assert empty_pc.add_unique_component("GPU") is True
    assert empty_pc.components == ("GPU",)

    assert pc.add_unique_component("SSD") is False
    assert pc.components == ("SSD",)

    try:
        pc.add_unique_component("")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    assert pc.components == ("SSD",)

    try:
        pc.add_unique_component("  ")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    assert pc.components == ("SSD",)

    try:
        pc.add_unique_component(123)
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")
    assert pc.components == ("SSD",)


# Задание 7


class RegularPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class SlottedPoint:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def run_experiment():
    print("\n--- Эксперимент с объектами ---")
    regular = RegularPoint(4, 15)
    slotted = SlottedPoint(4, 15)

    regular.x = 10
    slotted.x = 10
    print("1) x изменён:", regular.x, slotted.x)

    try:
        regular.xx = 1
        print("2) RegularPoint: xx добавлен")
    except AttributeError as e:
        print("2) RegularPoint: AttributeError:", e)
    try:
        slotted.xx = 1
        print("2) SlottedPoint: xx добавлен")
    except AttributeError as e:
        print("2) SlottedPoint: AttributeError:", e)

    print("3) RegularPoint __dict__:", regular.__dict__)
    print("3) SlottedPoint __dict__:", getattr(slotted, "__dict__", "нет"))

    regular.x = "abc"
    slotted.x = "abc"
    print("4) x = строка:", regular.x, slotted.x)

    print("5) getsizeof RegularPoint:", sys.getsizeof(regular))
    print("5) getsizeof SlottedPoint:", sys.getsizeof(slotted))
    print("5) getsizeof RegularPoint.__dict__:", sys.getsizeof(regular.__dict__))
    print("5) Python:", sys.version)


# Запуск


if __name__ == "__main__":
    run_preparation_experiment()
    run_practice()

    comp = Computer("Ноутбук", 16)
    comp.add_component(" SSD ")
    comp.add_component("SSD")
    comp.upgrade_memory(16)
    print("\n=== Computer ===")
    print(comp.name)
    print(comp.memory_gb)
    print(comp.components)
    print(str(comp))
    print(len(comp))
    print(comp[0])

    print("\n=== Вариант 4: add_unique_component ===")
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    pc.add_component("GPU")
    print(pc.components)
    print(pc.add_unique_component("SSD"))
    print(pc.add_unique_component("Wi-Fi"))
    print(pc.components)

    test_create_and_normalize()
    test_instance_independence()
    test_add_and_snapshot()
    test_str_len_getitem()
    test_memory_setter_valid()
    test_memory_invalid()
    test_invalid_strings()
    test_components_readonly()
    test_add_unique_component_main()
    test_add_unique_component_edge()
    print("\nВсе 10 тестов успешно пройдены!")

    run_experiment()
