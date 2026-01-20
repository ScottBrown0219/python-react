def build_ack(imei: str, command: str) -> str:
    return f"[CS*{imei}*0002*{command.upper()}]"