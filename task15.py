from mailbox_core import LinesContaining, run_task

JAVA_LINES = LinesContaining("java", title="Строк со словом java")

if __name__ == "__main__":
    run_task(JAVA_LINES)
