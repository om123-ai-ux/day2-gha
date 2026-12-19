def addition3(a,b,c):
     return a+b+c

def test_add():
     assert addition3(1,2,4) == 7
     assert addition3(3,4,5) == 12
     assert addition3(1,2,5) == -1

     