from pathlib import Path
import sys


def is_project_venv_active() -> bool:
    project_dir = Path(__file__).resolve().parent
    expected_env = project_dir / ".venv"
    return Path(sys.prefix).resolve() == expected_env.resolve()


print("Python 버전:", sys.version.split()[0])
print("Python 실행 경로:", sys.executable)
print("프로젝트 가상환경 사용 중:", is_project_venv_active())