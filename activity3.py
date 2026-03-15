class india:
    def capital(self):
        print("new dheli")

    def language(self):
        print("hindi")

    def typee(self):
        print("devoloping")


class usa:
    def capital(self):
        print("washington DC")

    def language(self):
        print("English")

    def typee(self):
        print("devoloped")


ind = india()
us = usa()

for nd in (ind,us):
    nd.capital()
    nd.language()
    nd.typee()