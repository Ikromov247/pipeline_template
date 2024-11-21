import os

commit_id = os.environ.get("COMMIT_ID")

if __name__=="__main__":
    print(f"COMMIT_ID = {commit_id}")

