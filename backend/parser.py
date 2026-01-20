def parse_message(msg: str):
    try:
        raw = msg.strip("[]").split("*")
        imei = raw[1]
        content = raw[3]
        parts = content.split(',')
        command = parts[0].lower()
        return {
            "imei": imei,
            "command": command,
            "parts": parts[1:]
        }
    except Exception as e:
        return None