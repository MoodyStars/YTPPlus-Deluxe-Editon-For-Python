import os
import shutil
import subprocess
from pathlib import Path

def find_ffmpeg():
    # Check env var first
    env = os.environ.get("FFMPEG_PATH")
    if env and Path(env).exists():
        return str(Path(env))
    # Check common names in PATH
    exe_names = ["ffmpeg.exe", "ffmpeg"]
    for name in exe_names:
        path = shutil.which(name)
        if path:
            return path
    # Check local folder
    local = Path(__file__).parent / "ffmpeg.exe"
    if local.exists():
        return str(local)
    raise FileNotFoundError("ffmpeg executable not found. Set FFMPEG_PATH or put ffmpeg.exe in PATH.")

def run_ffmpeg(args, show_console=False):
    """
    args: list of arguments (not including ffmpeg executable)
    """
    ffmpeg = find_ffmpeg()
    cmd = [ffmpeg] + args
    # On Windows, hide console unless requested
    if os.name == "nt" and not show_console:
        # subprocess CREATE_NO_WINDOW
        si = subprocess.STARTUPINFO()
        si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, startupinfo=si)
    else:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg failed: {' '.join(cmd)}\nSTDOUT: {proc.stdout.decode(errors='ignore')}\nSTDERR: {proc.stderr.decode(errors='ignore')}")
    return proc.stdout, proc.stderr