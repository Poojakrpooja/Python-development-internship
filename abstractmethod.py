from abc import ABC ,abstractmethod 
class phone:
    def voice_call(self):
        print("make voice calls ")
    def sms(self):
        print("we can send sms")
class camera(ABC):
    @abstractmethod 
    def click(self):
        pass 
    def record(self):
        pass            
class musicplayer(ABC):
    @abstractmethod 
    def play(self):
        pass
    @abstractmethod 
    def pause(Self):
        pass
    @abstractmethod 
    def stop(self):
        pass
class vivo(phone,camera,musicplayer): 
    def click(self):
        print("you can make multiple clicks")
    def record (self):
        print("you can record videos")
    def play(self):
        print("play the songs")
    def pause(self):
       print("pause the songs")             
    def stop(self):
        print("you have options to stop the songs")
    def fingerprint(self):
        print("fingerprint unlock available")
class poco(phone): 
    pass
if __name__=="__main__":
    o=vivo()
    o.voice_call()
    o.sms()
    o.click()
    o.record()
    o.play()
    o.pause()
    o.stop()
    o.fingerprint()
    o1 = poco()
    o1.voice_call()
    o1.sms()