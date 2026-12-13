
class DemoContextManager:
    """A simple demonstration of Python context manager protocol."""

    def __enter__(self):
        print("Entering context...")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context...")

        if exc_type is not None:
            print(f"Exception occurred: {exc_type.__name__}")
            print(f"Exception message: {exc_value}")

        return False


class FileManager:
    """Manage file resources using the context manager protocol."""

    def __init__(self, file_path, mode="r", encoding="utf-8"):
        valid_modes = {"r", "w", "a", "x"}
        
        if mode not in valid_modes:
            raise ValueError(f"Invalid file mode: {mode}")
        
        self.file_path = file_path
        self.mode = mode
        self.encoding = encoding
        self.file = None

    def __enter__(self):
        print(f"Opening file: {self.file_path}")

        try:
            self.file = open(                
            self.file_path,
            self.mode,
            encoding=self.encoding
            )
            
            return self.file
        
        except Exception:
            if self.file is not None and not self.file.closed:
                self.file.close()

            raise

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Closing file: {self.file_path}")

        try:
            if self.file is not None and not self.file.closed:
                self.file.close()

        finally:
            self.file = None

        return False

