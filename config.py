import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")

# Discord message links
ACECON_MSG_LINK = 'https://discord.com/channels/1261556132640456764/1427786162272997526/1430116186967904427'
ADVISORY_LINK = 'https://discord.com/channels/1536806630753177720/1543997425822212176'

# Role / User IDs
LEADER_ROLE_ID = 1558118542904266772
OWNER_ID = 803676742639550544  # joe

# Channel IDs
HQ_CHANNEL = 1543997712608006244
LOUNGE_CHANNEL = 1543996104532562030
LAB_CHANNEL = 1543996369533149275
ADVISORY_CHANNEL = 1543997425822212176
HANGOUT_CHANNEL = 1543997712608006244
NEWS_CHANNEL = 1543993323847426180

# ---------------------------------------------------------------------------
# Data output directories
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
LIBERATION_DIR = 'liberation'
EVENTS_DIR = 'events'
ML_DIR = 'ml'


def ensure_data_dirs():
    """Create data output directories if they don't exist."""
    os.makedirs('liberation', exist_ok=True)
    os.makedirs('events', exist_ok=True)
    os.makedirs('ml', exist_ok=True)
