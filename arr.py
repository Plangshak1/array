class Array:

    def __init__(self, value = []):
        self.value = value

    def __repr__(self):
        return f"{self.value}"

    def append(self, item):
        if not type(self.value) == list:
            print(f"type_error: can't append to type {type(self.value)}")
            return
        self.value += [item]


    def pop(self, index = None):
        
        if not type(self.value) == list:
            print(f"type_error: can't remove element from type {type(self.value)}")
            return

        if index == None:
            index = len(self.value) - 1

        if index == -1:
            self.value = self.value[ : index]
            return
        elif -len(self.value) < index < len(self.value):
            self.value = self.value[ : index] + self.value[index + 1 : ]
            return
        print("index_error: index is out of range")  


    def remove(self, item):
        if not type(self.value) == list:
            print(f"type_error: can't remove element from type{type(self.value)}")
            return

        for i in range(len(self.value)):
            if self.value[i] == item:
                self.value = self.value[ : i] + self.value[i + 1: ]
                return

        print("Item not found")

    def insert(self, index, item):
        if not type(self.value) == list:
            print(f"type_error: can't insert to type of {type(self.value)}")
            return

        self.value = self.value[ : index] + [item] + self.value[index : ]
    