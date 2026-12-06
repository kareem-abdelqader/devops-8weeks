import platform


def show_short():
    # one line only: OS + release + architecture
    print(f"{platform.system()} {platform.release()} {platform.machine()}")


def show_verbose():
    # one labeled line per item
    print("===== Linux Inventory =====")
    print(f"OS:             {platform.system()}")
    print(f"Release:        {platform.release()}")
    print(f"Architecture:   {platform.machine()}")
    print(f"Python version: {platform.python_version()}")
    print(f"Hostname:       {platform.node()}")


mode = input("Choose mode (short/verbose): ").strip().lower()

if mode == "short":
    show_short()
elif mode == "verbose":
    show_verbose()
else: 
    print(f"Error: '{mode}' is not a valid mode. Use short or verbose.")