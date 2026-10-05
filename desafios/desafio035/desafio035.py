from abc import ABC,abstractmethod

class File(ABC):
    def __init__(self,name,size):
        self.name=name
        self.size=size
        self._extension=None

    @property
    def full_name(self):
        return(f"{self.name}{self._extension}' ({self.size/1048576:.2f}MB)")



    @abstractmethod
    def open(self):
        pass

class PDF(File):
    def __init__(self, name, size,):
        super().__init__(name, size)
        self._extension=".pdf"
        
    def open(self):
         cauc=self.size/1048576
         print(f"Abrindo o arquivo '{self.name}{self._extension}' ({cauc:.2f}MB)no Adobe Reader") 


class DOC(File):
    def __init__(self,name,size):
        super().__init__(name,size)
        self._extension=".docx"
        
    def open(self):
        cauc=self.size/1048576
        print(f"Abrindo o arquivo '{self.name}{self._extension}' ({cauc:.2f}MB) no Microsoft Word")


def open_file(classe):
    return classe.open()


########################################################################


