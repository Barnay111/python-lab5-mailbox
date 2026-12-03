from mailbox_core import HeaderValue, run_task

CONFIDENCES = HeaderValue("X-DSPAM-Confidence", title="Значений X-DSPAM-Confidence")

if __name__ == "__main__":
    run_task(CONFIDENCES)
