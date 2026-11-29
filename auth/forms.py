class loginForm:
    class Field:
        data = ""    
        errors = []    

    email = Field()     
    password = Field()   

    def hidden_tag(self):
        return ""   