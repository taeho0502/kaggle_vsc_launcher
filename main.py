import subprocess
import webbrowser
import time

from pathlib import Path



# 1. Kaggle Kernel Check
def check_kernel(k_dir: str) -> str:
    

    try: 
        result = subprocess.run(["kaggle", "kernels", "status", k_dir],
                                capture_output=True, text=True)
    except FileNotFoundError:
        raise RuntimeError("Please Install Kaggle CLI First. \nTerminal 'pip install kaggle'")


    if result.returncode != 0:
        raise RuntimeError(result.stderr)
    else:
        return result.stdout.strip()

    

# 2. Opening VS Code
def open_vsc(vsc_dir: Path | None = None) -> None:
    cmd = ['open', '-a', 'Visual Studio Code']

    if vsc_dir is not None:
        cmd.append(str(vsc_dir))

    try: 
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError:
        raise RuntimeError("VS Code Unavialable.\nPlease Check VSC installation Status.")

def open_kaggle(url: str) -> None:
    webbrowser.open(url)
    print("[Bottom-Left Corner]\nView Active Events / ··· / Stop Session")



# 3. Kaggle Kernel Timer
class SessionTimer:
    def __init__(self, dur_hrs: int = 12) -> None:
        self.total_sec = dur_hrs * 3600
        self.end_time: float | None = None

    def start(self) -> None:
        self.end_time = time.monotonic() + self.total_sec

    def stop(self) -> None:
        self.end_time = None

    def remain_sec(self) -> int:
        if self.end_time is None:
            return self.total_sec
        else:
            remain = max(0, int(self.end_time - time.monotonic()))
            return remain

    @staticmethod
    def format_time(remain: int) -> str:
        h, h1 = divmod(remain, 3600)
        m, s = divmod(h1, 60)

        result_sec = f"{h:02d}:{m:02d}:{s:02d}"
        return result_sec
        


# 4. Github Backup
def git_backup(repo_dir: Path, massage: str) -> str:
    if (repo_dir / ".git").is_dir() is not True:
        raise ValueError('Invalid Git Repository Direction')

    msg = massage.strip()

    if not msg:
        raise ValueError("Please Enter a Commit Message.")

    s_cmd = ['git', 'status', '--porcelain']
    stat = subprocess.run(s_cmd, cwd=repo_dir, capture_output=True, text=True)

    if stat.stdout.strip() == "":
        return 'No Changes.\nBackup Skipped.'

    a_cmd = ['git', 'add', '.']
    c_cmd = ['git', 'commit', '-m', msg]
    p_cmd = ['git', 'push']

    a = subprocess.run(a_cmd, cwd=repo_dir, capture_output=True, text=True)
    if a.returncode != 0 :
        raise RuntimeError(a.stderr)

    c = subprocess.run(c_cmd, cwd=repo_dir, capture_output=True, text=True)
    if c.returncode != 0 :
        raise RuntimeError(c.stderr)

    p = subprocess.run(p_cmd, cwd=repo_dir, capture_output=True, text=True)
    if p.returncode != 0 :
        raise RuntimeError(p.stderr)

    return "Github Backup Complete !"

    
