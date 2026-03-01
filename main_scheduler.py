from src.scheduler.clients_scheduler import create_scheduler
import time


def main() -> None:
    """
    Start the background scheduler for automated client reminders and cleanup.

    This function initializes the scheduler using `create_scheduler()`, starts it,
    and keeps the script running indefinitely to allow scheduled jobs to execute.

    The scheduler will:
        - Send payment reminders to clients
        - Remove clients whose payments are overdue

    Pressing Ctrl+C (KeyboardInterrupt) or receiving a system exit signal
    will safely shut down the scheduler.
    """
    scheduler = create_scheduler()
    scheduler.start()
    print(f"[SCHEDULER] starting ... ")

    try:
        while True:
            time.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        print(f"[SCHEDULER] Stopping ... ")

if __name__ == '__main__':
    main()