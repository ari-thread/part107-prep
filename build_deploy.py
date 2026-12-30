"""Copy only the public web files into deploy/ so tests, tools and notes are never uploaded."""
import pathlib, shutil, subprocess

root = pathlib.Path(__file__).resolve().parent
out = root / "deploy"
shutil.rmtree(out, ignore_errors=True)
out.mkdir()
public = {".html", ".js", ".css", ".svg", ".webmanifest", ".xml", ".txt"}
tracked = subprocess.check_output(["git", "ls-files"], cwd=root, text=True).splitlines()
private = {"license_test_mock.js"}  # test helper added by the verified-license branch
names = [n for n in tracked if "/" not in n and pathlib.Path(n).suffix in public and n not in private]
for n in names:
    shutil.copy2(root / n, out / n)
# Embeddable tool pages live in embed/ (tracked files only).
embed = [n for n in tracked if n.startswith("embed/") and pathlib.Path(n).suffix == ".html"]
if embed:
    (out / "embed").mkdir()
    for n in embed:
        shutil.copy2(root / n, out / n)
print(f"{len(names) + len(embed)} files in deploy/")
