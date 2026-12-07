import sys
from calculator import add
from checks import check
from version import VERSION
if __name__ == '__main__':
    if '--test' in sys.argv:
        check()
    else:
        print(f'Calculator {VERSION}: 2 + 3 = {add(2, 3)}')
