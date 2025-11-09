from datetime import datetime

def formatar_data(data_iso):
    """Converte data ISO (YYYY-MM-DD HH:MM:SS) para formato legível."""
    try:
        return datetime.fromisoformat(data_iso).strftime("%d/%m/%Y %H:%M")
    except Exception:
        return data_iso
