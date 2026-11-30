print ("=== print from py_tow.py ===")
print()
print(__name__)

def test():
    print()
    print("hello from test() in py_tow.py")

if __name__ == "__main__":
    print("=== py_tow.py is being run directly ===")
else:
    print("=== You are not running py_tow.py directly ===")