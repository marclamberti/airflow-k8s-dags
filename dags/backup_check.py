import socket

from airflow.sdk import dag, task


@dag(schedule=None, tags=["section_8"])
def backup_check():
    @task
    def check():
        print(f"Checking last night's backups in pod {socket.gethostname()}")

    check()


backup_check()
