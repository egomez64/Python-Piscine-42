import sys


if len(sys.argv) == 1 :
    sys.exit()
if len(sys.argv) > 2 :
    print("AssertionError: more than one argument is provided")
    sys.exit()

if not (sys.argv[1]).lstrip("+-").isdigit() :   # lstrip remove every iteration of a char at the start of a string (--7 -> 7).
    print("AssertionError: argument is not an integer")
    sys.exit()
try :   # testing the int casting : lstrip valid "--7" so we need to verify our casting to avoid an eventual crash.
    nb = int(sys.argv[1])
except ValueError :
    print("AssertionError: argument is not an integer")
    sys.exit()

if nb % 2 :
    print("I'm Odd.")
else :
    print("I'm Even.")