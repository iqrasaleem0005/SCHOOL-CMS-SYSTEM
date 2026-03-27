import os
import shutil
import sqlite3
from datetime import datetime
from app.utils.resource_path import get_data_path

def create_backup() -> str:
    """
    Create a timestamped backup of the SQLite database.
    Uses SQLite's built-in backup API for a safe hot-copy (no need to close connections).
    Returns the path to the backup file.
    """
    db_path = get_data_path('database/sms.db')
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_dir = get_data_path('backups/')
    backup_path = os.path.join(backup_dir, f'sms_backup_{timestamp}.db')

    # Guard clause if db doesn't exist yet
    if not os.path.exists(db_path):
        # Create empty dummy or fail silently on dev setup
        return None

    source_conn = sqlite3.connect(db_path)
    backup_conn = sqlite3.connect(backup_path)
    source_conn.backup(backup_conn)
    backup_conn.close()
    source_conn.close()
    return backup_path

def restore_from_backup(backup_file_path: str) -> bool:
    """
    Restore database from a backup .db file.
    Validates it is a valid SQLite database before replacing the live db.
    Creates a pre-restore backup first as a safety net.
    """
    # Validate the file is a real SQLite database
    try:
        conn = sqlite3.connect(backup_file_path)
        conn.execute('SELECT name FROM sqlite_master WHERE type="table"')
        conn.close()
    except sqlite3.DatabaseError:
        raise ValueError('The selected file is not a valid SQLite database.')

    # Safety backup before overwriting
    create_backup()

    # Replace live database
    db_path = get_data_path('database/sms.db')
    shutil.copy2(backup_file_path, db_path)
    return True

def list_backups() -> list[dict]:
    """Return list of available backup files with metadata."""
    backup_dir = get_data_path('backups/')
    backups = []
    if os.path.exists(backup_dir):
        for f in sorted(os.listdir(backup_dir), reverse=True):
            if f.endswith('.db'):
                path = os.path.join(backup_dir, f)
                backups.append({
                    'filename': f,
                    'path': path,
                    'size_kb': round(os.path.getsize(path) / 1024, 1),
                    'created_at': datetime.fromtimestamp(os.path.getctime(path)).isoformat()
                })
    return backups

def auto_backup_if_needed():
    """
    Called on app startup. Creates a backup if no backup exists for today.
    Keeps only the last 30 daily backups, deletes older ones.
    """
    today = datetime.now().strftime('%Y%m%d')
    backup_dir = get_data_path('backups/')
    
    if not os.path.exists(backup_dir):
        return
        
    today_backups = [f for f in os.listdir(backup_dir) if f.startswith(f'sms_backup_{today}')]
    if not today_backups:
        create_backup()

    # Cleanup old backups — keep last 30
    all_backups = sorted([f for f in os.listdir(backup_dir) if f.endswith('.db')])
    for old_backup in all_backups[:-30]:
        try:
            os.remove(os.path.join(backup_dir, old_backup))
        except OSError:
            pass
