
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.enregistrement import EnregistreurDB

def test_mongo_connection():
    db = EnregistreurDB()
    assert db.collection is not None
