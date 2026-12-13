from abc import ABC ,abstractmethod

class smartdevice(ABC):
    def show_device(self,name):
        print(f"Device name: ",name)
    @abstractmethod
    def turn_on(self):
        pass
class smartlight(smartdevice):
    def turn_on(self):
        print("The smart light is now on")
class smartfan(smartdevice):
    def turn_on(self):
        print("The smart fan is now on")
class smartspeaker(smartdevice):
    def turn_on(self):
        print("The smart speaker is now on")

smart_light = smartlight()
smart_fan = smartfan()
smart_speaker = smartspeaker()

smart_light.show_device("philips")
smart_light.turn_on()

smart_fan.show_device("echo")
smart_light.turn_on()

smart_speaker.show_device("LG")
smart_speaker.turn_on()

class securitycamera():
    def check_status():
        print("The security camera is currently recording")
class doorlock():
    def check_status():
        print("door is locked")
for my_devices in [doorlock,securitycamera]:
    my_devices.check_status()





