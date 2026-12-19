def addition3(a,b,c):
     return a+b+c

def test_add():
     assert addition3(1,3,4) == 8
     assert addition3(1,4,5) == 10
     assert addition3(-1,5,4) == 2