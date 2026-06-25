from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_DIR = PROJECT_ROOT / "data" # /를 사용해도 되는 이유 PROJECT_ROOT이 Path 객체이기 때문입니다. Path 객체는 / 연산자를 오버로딩하여 경로를 결합할 수 있습니다.    
DB_PATH = DATA_DIR / "quant.db"

