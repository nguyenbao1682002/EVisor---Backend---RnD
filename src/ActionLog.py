# src/ActionLog.py
from datetime import datetime
import json

def insert_action_log(conn, task_id: str, user_id: str, user_name: str, action_type: str, function_name: str, description: str, history: any = None):
    """
    Thực thi lưu bản ghi Log Action cấu trúc mới vào Database PostgreSQL
    """
    try:
        cursor = conn.cursor()
        
        history_str = json.dumps(history, default=str, ensure_ascii=False) if isinstance(history, (dict, list)) else (str(history) if history else None)
        
        query = """
            INSERT INTO public."ActionLog" ("task_id", "user_id", "user_name", "action_type", "function_name", "description", "history", "created_at")
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(query, (
            task_id,
            user_id,
            user_name,
            action_type,
            function_name,
            description,
            history_str,
            datetime.now()
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Lỗi SQL thực thi insert_action_log: {str(e)}")
        return False
    finally:
        if 'cursor' in locals():
            cursor.close()