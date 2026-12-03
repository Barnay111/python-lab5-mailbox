from mailbox_core import CountMatching, run_task

COUNT_LINES = CountMatching(lambda line: True, title="Строк в файле")

if __name__ == "__main__":
    run_task(COUNT_LINES)
