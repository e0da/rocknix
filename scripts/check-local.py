import subprocess
from pathlib import Path


def run(*arguments, **options):
    return subprocess.run(arguments, check=True, **options)


device = Path("projects/ROCKNIX/devices/RK3326")
settings = device / "linux/linux.aarch64.conf"
if "CONFIG_ARCH_ROCKCHIP=y" not in settings.read_text().splitlines():
    raise SystemExit(f"{settings} must select Rockchip support")

shell_sources = (
    "scripts/get_env",
    "scripts/image",
    "scripts/build",
    device / "options",
    device / "bootloader/update.sh",
)
for source in shell_sources:
    run("bash", "-n", str(source))

patches = run("git", "ls-files", "-z", "--", f"{device}/*.patch",
              capture_output=True).stdout.split(b"\0")[:-1]
if not patches:
    raise SystemExit("no tracked patches found for RK3326")
for patch in patches:
    run("git", "apply", "--numstat", "--", patch, stdout=subprocess.DEVNULL)

recipe = run("make", "--dry-run", "docker-RK3326", capture_output=True, text=True)
if "make RK3326" not in recipe.stdout:
    raise SystemExit("Docker release recipe must select RK3326")
print(f"RK3326 config, {len(shell_sources)} shell sources and {len(patches)} patches checked.")
