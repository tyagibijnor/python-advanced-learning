
from context_managers import FileManager


def main():
    file_path = "employee_demo.txt"

    # Write employee data
    with FileManager(file_path, "w") as file:
        file.write("101, Navneet, Product Development\n")
        file.write("102, Rahul, Software Engineering\n")

    print("\nWriting operation completed.")

    # Read employee data
    with FileManager(file_path, "r") as file:
        content = file.read()
        print("\nEmployee Records:")
        print(content)

    print("Reading operation completed.")


def test_file_cleanup_on_exception():
    print("\n--- Exception Cleanup Test ---")

    try:
        with FileManager("employee_demo.txt", "r") as file:
            print("Reading first employee:")
            print(file.readline().strip())

            raise RuntimeError("Simulated processing failure")

    except RuntimeError as error:
        print(f"Exception caught: {error}")

    print(f"Is file closed? {file.closed}")


def test_file_open_failure():
    print("\n--- File Acquisition Failure Test ---")

    try:
        with FileManager("missing_employee.txt", "r") as file:
            print(file.read())

    except FileNotFoundError as error:
        print(f"File acquisition failed: {error}")


if __name__ == "__main__":
    main()
    test_file_cleanup_on_exception()
    test_file_open_failure()
