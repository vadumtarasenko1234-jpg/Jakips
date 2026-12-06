import os


def main():
    trigger = os.environ.get("GITHUB_EVENT_NAME", "local")
    name = os.environ.get("LABA5_NAME", "Executer")

    print(f"Workflow trigger: {trigger}")
    if trigger == "schedule":
        print("Scheduled task ran.")
    elif name == "Executer":
        print("Greeting skipped for the default name.")
    else:
        print(f"Hello, {name}!")


if __name__ == "__main__":
    main()
