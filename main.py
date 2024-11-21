"""Dummy main file that will get executed when the container is built. 
It prints the current git commit id, which helps in identifying 
whether the rollback functionality is correct."""
import os

commit_id = os.environ.get("COMMIT_ID")

if __name__=="__main__":
    print(f"COMMIT_ID = {commit_id}")

