from rich import print
from rich.panel import Panel
from rich.padding import Padding

class Message:
    def __init__(self,message:str,type:str = "AVISO",icon:int = "speech_balloon"):
        self._message=message
        self._type= type
        self._icon= icon

  
    
    def show(self):
       panel = Panel(
            self._message,
            title=f":{self._icon}: {self._type} :{self._icon}:",
            style="white on black",
            width=50
        )
       return panel

class Error(Message):
    def __init__(self,message):
        super().__init__(message,type="ERRO",icon = "prohibited")

    def show(self):
        panel = Panel(
            self._message,
            title=f":{self._icon}: {self._type} :{self._icon}:",
            style="yellow on #880000",
            width=50
        )
        return panel
        


class Alert(Message):
    def __init__(self,message):
        super().__init__(message,"ALERTA","warning")

    def show(self):
        panel = Panel(
            self._message,
            title=f":{self._icon}: {self._type} :{self._icon}:",
            style="black on #ffc107",
            width=50
        )
        return panel





# speech_balloon balão
# no_entry proibido 
# warning tirangulo amrelo
