#***************************************************
# MSSV: 202418977
# Họ và tên: Đào Quý Sang
#***************************************************
from abc import ABC, abstractmethod

class IDevice(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass


class ILockable(ABC):
    @abstractmethod
    def lock(self):
        pass

    @abstractmethod
    def unlock(self):
        pass


class SmartLight(IDevice):
    def __init__(self, name):
        self.name = name

    def turn_on(self):
        pass

    def turn_off(self):
        pass


class SmartFan(IDevice):
    def __init__(self, name):
        self.name = name

    def turn_on(self):
        pass

    def turn_off(self):
        pass


class SmartDoor(IDevice, ILockable):
    def __init__(self, name):
        self.name = name

    def turn_on(self):
        pass

    def turn_off(self):
        pass

    def lock(self):
        pass

    def unlock(self):
        pass


class DeviceFactory:
    @staticmethod
    def create(type_name, name):
        pass


class HomeConfiguration:
    def __init__(self):
        self.home_name = "My Home"
        self.night_light_level = 30

    @classmethod
    def instance(cls):
        pass


class SmartHomeFacade:
    def __init__(self, light, fan, door):
        self._light = light
        self._fan = fan
        self._door = door

    def go_to_work(self):
        pass

    def go_to_sleep(self):
        pass


def main():
    pass


if __name__ == "__main__":
    main()
