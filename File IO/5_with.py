with open("D:\PYTHON_LEARNING 2\sizuka.txt","r") as f:  # context manager
    content = f.read()
    print(content)

    # No need to write f.closse() because when we using with sytax 