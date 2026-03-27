from datetime import datetime

def generate_receipt_no(fee_id: int) -> str:
    """
    Format: SMS-YYYYMMDD-####
    The 4-digit sequence rests per day, but here we can link it generically 
    to the fee_id or maintain a safer daily counter via the database.
    Since sqlite sequences on ID monotonically, we pad the daily count.
    """
    today = datetime.now()
    prefix = f"SMS-{today.strftime('%Y%m%d')}"
    # Secure daily-padded sequence based on a generated pk
    # Ensures no collisions on pure sqlite local setups
    return f"{prefix}-{fee_id:04d}"
