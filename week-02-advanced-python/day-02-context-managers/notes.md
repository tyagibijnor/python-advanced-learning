
Note : A context manager automatically releases resources when execution leaves the context block, even if an exception occurs.

Question : Why is with open() safer than manually using open() and close()?

Answer : with open() is safer because Python automatically closes the file when execution leaves the context block, whether execution completes normally or an exception occurs.

Question : Why return self from __enter__()?
Answer : return self returns the current context manager object, which gets assigned to the variable specified after as.

Question: Why three exception-related parameters?
Answer: exc_type: Identifies the exception class.
exc_value: Contains the exception instance and its message.
traceback: Provides information about where the exception occurred.

Q: What is the purpose of return False?
A: Do not suppress an exception. Allow Python to propagate it normally.
Even if no exception occurred, returning False is perfectly valid.

Note : The return value of __exit__() determines whether an exception raised inside the context is suppressed or propagated.

Q: Why is checking file.closed more reliable than simply checking whether the message Closing file was printed?

A: Checking file.closed is more reliable because it verifies the actual state of the file resource. Printing a closing message only confirms that a particular statement executed; it does not guarantee that the file was successfully closed.

Qus: What is contextlib.contextmanager?
Ans: contextlib.contextmanager is a decorator that converts a generator function into a context manager. It allows us to manage resource acquisition and cleanup without explicitly implementing __enter__() and __exit__() methods.

Qus: What is the role of yield in a generator-based context manager?
Ans: yield temporarily pauses the generator function and transfers control to the with block. It can also provide a value to the with statement. After the with block finishes, execution resumes from the point immediately after yield.

Qus: Why do we use try/finally around yield?
Ans: We use try/finally to ensure that resources are released even if an exception occurs inside the with block. The finally block guarantees cleanup, while exceptions normally continue propagating.
