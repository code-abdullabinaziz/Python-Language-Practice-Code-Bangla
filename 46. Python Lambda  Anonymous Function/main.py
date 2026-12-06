my_intro = lambda result: print(f'Result is: {result}')


def details(a, b, call):
  total = a + b
  call(total)
  
details(5, 5, my_intro)