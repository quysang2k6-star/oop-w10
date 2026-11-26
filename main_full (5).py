#***************************************************
# MSSV: 202418977
# Họ và tên: Đào Quý Sang
#***************************************************
import threading
from abc import ABC, abstractmethod


class IDevice(ABC):
    @abstractmethod
    def turn_on(self): ...

    @abstractmethod
    def turn_off(self): ...


class ILockable(ABC):
    @abstractmethod
    def lock(self): ...

    @abstractmethod
    def unlock(self): ...


class SmartLight(IDevice):
    def __init__(self, name):
        self.name = name
        self.is_on = False

    def turn_on(self):
        self.is_on = True
        print(f"  {self.name}: ON")

    def turn_off(self):
        self.is_on = False
        print(f"  {self.name}: OFF")


class SmartFan(IDevice):
    def __init__(self, name):
        self.name = name
        self.is_on = False

    def turn_on(self):
        self.is_on = True
        print(f"  {self.name}: ON")

    def turn_off(self):
        self.is_on = False
        print(f"  {self.name}: OFF")


class SmartDoor(IDevice, ILockable):
    def __init__(self, name):
        self.name = name
        self.is_on = False
        self.is_locked = False

    def turn_on(self):
        self.is_on = True
        print(f"  {self.name}: ON")

    def turn_off(self):
        self.is_on = False
        print(f"  {self.name}: OFF")

    def lock(self):
        self.is_locked = True
        print(f"  {self.name}: LOCKED")

    def unlock(self):
        self.is_locked = False
        print(f"  {self.name}: UNLOCKED")


class DeviceFactory:
    _types = {"light": SmartLight, "fan": SmartFan, "door": SmartDoor}

    @staticmethod
    def create(type_name, name):
        if not isinstance(type_name, str):
            raise ValueError("type phải là chuỗi")  
        cls = DeviceFactory._types.get(type_name.strip().lower())
        if cls is None:
            raise ValueError(f"Unsupported device type: {type_name}")  
        return cls(name)

class HomeConfiguration:
    _instance = None
    _lock = threading.Lock()
    _token = object()  

    def __init__(self, token=None):
        if token is not HomeConfiguration._token:
            raise RuntimeError("Dùng HomeConfiguration.instance() thay vì gọi constructor")
        self.home_name = "My Home"
        self.night_light_level = 30

    @classmethod
    def instance(cls):
        if cls._instance is None:  
            with cls._lock:
                if cls._instance is None: 
                    cls._instance = cls(cls._token)
        return cls._instance

 
class SmartHomeFacade:
    def __init__(self, light, fan, door):
        if not isinstance(light, IDevice) or not isinstance(fan, IDevice):
            raise ValueError("light và fan phải là IDevice")
        if not isinstance(door, ILockable):
            raise ValueError("door phải là ILockable")
        self._light = light
        self._fan = fan
        self._door = door

    def go_to_work(self):
        print("[CHẾ ĐỘ] Đi làm")
        self._light.turn_off()
        self._fan.turn_off()
        self._door.lock()

    def go_to_sleep(self):
        print("[CHẾ ĐỘ] Đi ngủ")
        self._fan.turn_off()
        self._door.lock()
        self._light.turn_on()
        level = HomeConfiguration.instance().night_light_level
        print(f"  Night light level: {level}%")



def thu(nhan, ham, *tham_so):
    try:
        ham(*tham_so)
        print(f"{nhan}: KHÔNG có lỗi (không đúng kỳ vọng)")
    except (ValueError, RuntimeError) as e:
        print(f"{nhan}: {type(e).__name__} - {e}")


def main():
    print("== T1. Factory tạo đúng kiểu ==")
    light = DeviceFactory.create("light", "Living room light")
    fan = DeviceFactory.create(" FAN ", "Living room fan")  
    door = DeviceFactory.create("Door", "Main door")
    print(f"  {type(light).__name__}, {type(fan).__name__}, {type(door).__name__} "
          "(mong đợi SmartLight, SmartFan, SmartDoor)")
    print(f"  Door là ILockable: {isinstance(door, ILockable)}; "
          f"Light là ILockable: {isinstance(light, ILockable)} (mong đợi True, False)")

    print("\n== T2. Loại chưa hỗ trợ ==")
    thu("Tạo camera", DeviceFactory.create, "camera", "Camera")

    print("\n== T3. Singleton ==")
    c1, c2 = HomeConfiguration.instance(), HomeConfiguration.instance()
    if c1 is not c2:
        raise Exception("Singleton implementation is incorrect.")
    print(f"  Cùng một đối tượng: {c1 is c2} (mong đợi True)")
    c1.night_light_level = 20
    print(f"  Đổi qua c1 -> c2 đọc {c2.night_light_level} (mong đợi 20)")
    c1.night_light_level = 30
    thu("Gọi constructor trực tiếp", HomeConfiguration)

    print("\n== T4. GoToWork ==")
    light.turn_on(); fan.turn_on(); door.unlock()  
    facade = SmartHomeFacade(light, fan, door)
    facade.go_to_work()
    print(f"  Đèn tắt {not light.is_on}, quạt tắt {not fan.is_on}, cửa khóa {door.is_locked} (mong đợi True)")

    print("\n== T5. GoToSleep ==")
    fan.turn_on(); door.unlock()
    facade.go_to_sleep()
    print(f"  Quạt tắt {not fan.is_on}, cửa khóa {door.is_locked}, đèn bật {light.is_on} (mong đợi True)")

    print("\n== Mở rộng: Facade với mức sáng thay đổi ==")
    HomeConfiguration.instance().night_light_level = 10
    facade.go_to_sleep()
    HomeConfiguration.instance().night_light_level = 30

    print("\n== Mở rộng: Client vẫn điều khiển riêng từng thiết bị ==")
    door.unlock()
    thu("Facade với door sai kiểu", SmartHomeFacade, light, fan, fan)


if __name__ == "__main__":
    main()
