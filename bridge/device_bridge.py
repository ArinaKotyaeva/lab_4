from abc import ABC, abstractmethod

class Device(ABC):
    @abstractmethod
    def is_enabled(self):
        pass
    
    @abstractmethod
    def enable(self):
        pass
    
    @abstractmethod
    def disable(self):
        pass
    
    @abstractmethod
    def get_volume(self):
        pass
    
    @abstractmethod
    def set_volume(self, percent):
        pass
    
    @abstractmethod
    def get_channel(self):
        pass
    
    @abstractmethod
    def set_channel(self, channel):
        pass

class TV(Device):
    def __init__(self):
        self.enabled = False
        self.volume = 50
        self.channel = 1
    
    def is_enabled(self):
        return self.enabled
    
    def enable(self):
        self.enabled = True
        print("Телевизор включен")
    
    def disable(self):
        self.enabled = False
        print("Телевизор выключен")
    
    def get_volume(self):
        return self.volume
    
    def set_volume(self, percent):
        self.volume = percent
        print(f"Громкость телевизора установлена на {percent}%")
    
    def get_channel(self):
        return self.channel
    
    def set_channel(self, channel):
        self.channel = channel
        print(f"Канал телевизора установлен на {channel}")

class Radio(Device):
    def __init__(self):
        self.enabled = False
        self.volume = 30
        self.channel = 88.5
    
    def is_enabled(self):
        return self.enabled
    
    def enable(self):
        self.enabled = True
        print("Радио включено")
    
    def disable(self):
        self.enabled = False
        print("Радио выключено")
    
    def get_volume(self):
        return self.volume
    
    def set_volume(self, percent):
        self.volume = percent
        print(f"Громкость радио установлена на {percent}%")
    
    def get_channel(self):
        return self.channel
    
    def set_channel(self, channel):
        self.channel = channel
        print(f"Частота радио установлена на {channel} FM")

class RemoteControl:
    def __init__(self, device):
        self.device = device
    
    def toggle_power(self):
        if self.device.is_enabled():
            self.device.disable()
        else:
            self.device.enable()
    
    def volume_down(self):
        self.device.set_volume(self.device.get_volume() - 10)
    
    def volume_up(self):
        self.device.set_volume(self.device.get_volume() + 10)
    
    def channel_down(self):
        self.device.set_channel(self.device.get_channel() - 1)
    
    def channel_up(self):
        self.device.set_channel(self.device.get_channel() + 1)

class AdvancedRemoteControl(RemoteControl):
    def mute(self):
        self.device.set_volume(0)
        print("Устройство заглушено")

class Renderer(ABC):
    @abstractmethod
    def render_circle(self, radius):
        pass

class VectorRenderer(Renderer):
    def render_circle(self, radius):
        print(f"Отрисовка круга радиусом {radius} в векторном формате")

class RasterRenderer(Renderer):
    def render_circle(self, radius):
        print(f"Отрисовка круга радиусом {radius} в растровом формате")

class Shape:
    def __init__(self, renderer):
        self.renderer = renderer
    
    def draw(self):
        pass
    
    def resize(self, factor):
        pass

class Circle(Shape):
    def __init__(self, renderer, radius):
        super().__init__(renderer)
        self.radius = radius
    
    def draw(self):
        self.renderer.render_circle(self.radius)
    
    def resize(self, factor):
        self.radius *= factor