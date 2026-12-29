"""Run Goose with GMI Cloud in a temporary directory, using a single local tool."""
import os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

MODEL = "deepseek-ai/DeepSeek-V4-Flash-0731"
HOST = "https://api.gmi-serving.com"
PROMPT = ("Call the check_duration tool exactly once. Choose the Python expression for elapsed "
          "seconds at a positive frame rate, preserving partial seconds. Report the tool result "
          "and explain how long 12 frames at 24 fps lasts in one sentence.")
root = Path(__file__).resolve().parent

def run():
    cli = shutil.which("goose")
    if not cli or not os.getenv("GMI_API_KEY"):
        sys.exit("Install Goose CLI and set GMI_API_KEY.")
    if not sys.executable.isascii() or " " in sys.executable:
        sys.exit("Use a Python executable path without spaces and with ASCII characters.")
    with tempfile.TemporaryDirectory(prefix="frame-test-") as tmp:
        work = Path(tmp)
        for name in ("frame_tool.py", "check.py"):
            shutil.copyfile(root / name, work / name)
        env = {k:v for k,v in os.environ.items() if k.upper() in
               ("PATH","SYSTEMROOT","WINDIR","TEMP","TMP","PATHEXT","COMSPEC","SYSTEMDRIVE","LANG")}
        env.update(HOME=tmp, USERPROFILE=tmp, APPDATA=tmp, LOCALAPPDATA=tmp,
                   GOOSE_PATH_ROOT=tmp, GOOSE_TELEMETRY_ENABLED="false",
                   OPENAI_API_KEY=os.environ["GMI_API_KEY"], OPENAI_HOST=HOST,
                   OPENAI_BASE_PATH="v1/chat/completions", GOOSE_MODE="auto", NO_COLOR="1")
        print("Goose CLI",subprocess.check_output([cli,"--version"],env=env,text=True,cwd=tmp).strip())
        print("GMI Cloud",HOST,MODEL)
        print("12 frames at 24 fps | preserve fractional seconds",flush=True)
        started = time.monotonic()
        result = subprocess.run([cli,"run","--no-profile","--no-session","--max-turns","3",
            "--provider","openai","--model",MODEL,"--with-extension",
            "frames:"+Path(sys.executable).as_posix()+" -I frame_tool.py","-q","-t",PROMPT],
            cwd=tmp,env=env,capture_output=True,timeout=120)
        output=(result.stdout+result.stderr).decode("utf8","replace").replace(env["OPENAI_API_KEY"],"[redacted]").replace(tmp,"[temp]")
        if result.returncode or not (work/"frames.py").is_file():
            print(output[:950])
            sys.exit("No verified run. Check the provider and tool settings.")
        code = (work/"frames.py").read_text()
        print("check_duration -> frames.py")
        print(code.strip())
        if code != "def seconds(frames, fps):\n    return frames / fps\n":
            sys.exit("Incorrect expression.")
        if (root/"check.py").read_bytes() != (work/"check.py").read_bytes():
            sys.exit("Checks changed.")
        print(subprocess.check_output([sys.executable,"-B","check.py"],cwd=tmp,text=True,env={k:v for k,v in env.items() if k!="OPENAI_API_KEY"}).strip())
        print("Model reply:",output[:430])
        print("Elapsed: %.2f s"%(time.monotonic()-started))
if __name__=="__main__":
    run()
