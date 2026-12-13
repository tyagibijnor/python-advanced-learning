
from contextlib import contextmanager

@contextmanager
def demo_context_manager():
    print("Entering context")

    try:
        yield
    finally:
        print("Exiting context")

with demo_context_manager():
    print("Inside with block")

    
@contextmanager
def test_msg():
    print("Opening database connection...")

    try:
        yield "employee_db"
    finally:
        print("Closing database connection...")


with test_msg() as database:
    print(f"Connected to {database}")
    print("Executing query...")
    
try:
    with test_msg():
        print("Connected to employee_db")
        print("Executing query...")

        raise RuntimeError("Database query failed!")

except RuntimeError as error:
    print(f"Error caught: {error}")