
import json

from pathlib import Path 
from urllib.parse import urlparse



# 1. Kaggle URL Parsing
def parse_url(url: str) -> str:
    u = urlparse(url).path
    u1 = u.strip("/").split("/")
    u2 = u1[1:]

    if len(u1) != 3 or u1[0] != "code":
        raise ValueError("Kaggle Notebook URL Form is Invalid")

    k_dir = f"{u2[0]}/{u2[1]}"
    print(k_dir)
    return k_dir



# 2. Kaggle Credentials Saving
def save_cred(username: str, api_key: str) -> Path:

    if len(username.strip()) == 0 or len(api_key.strip()) == 0:
        raise ValueError("Please Enter Kaggle Account Informations.")

    cred_path = Path("~/.kaggle/kaggle.json").expanduser()
    cred_path.parent.mkdir(parents=True, exist_ok=True)

    cred = {"username": username, "key": api_key}
    cred_path.write_text(json.dumps(cred, indent=4), encoding="utf-8")

    cred_path.chmod(0o600)

    print(f"Save Completed : {cred_path}")
    return cred_path
