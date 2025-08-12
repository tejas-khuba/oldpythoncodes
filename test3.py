# try:
#     print(9/0)
# except ZeroDivisionError as err:
#     print(str(err))
import logging
podbaystatus=True
print("Welcome")
logging.basicConfig(level=logging.DEBUG,format="%(asctime)s : %(levelname)s : %(message)s")
logging.debug("you need to take care about some things")
assert podbaystatus,"The podbaystatus should be True"
try:
    podbaystatus=False
    print("In try block")
except AssertionError as err:
    print("Exception occured(Assertion error):",str(err))

print("Bye")
