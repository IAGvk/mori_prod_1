from pydantic import BaseModel
import json
import os
from typing import List, Dict, Union
import string
from datetime import datetime

def generate_next_id(existing_ids: List[str]) -> str:
    if not existing_ids:
        return "60c72b2f9b1d4e001c8f8c1a"
    
    last_id = existing_ids[-1]
    last_char = last_id[-1]
    base_id = last_id[:-1]
    
    chars = string.ascii_lowercase
    
    if last_char == 'z':
        return increment_previous_char(last_id)
    else:
        next_char_index = chars.index(last_char) + 1
        return f"{base_id}{chars[next_char_index]}"

def increment_previous_char(id_str: str) -> str:
    chars = list(id_str)
    
    for i in range(len(chars)-1, -1, -1):
        if chars[i] in string.ascii_lowercase:
            if chars[i] != 'z':
                chars[i] = string.ascii_lowercase[string.ascii_lowercase.index(chars[i]) + 1]
                for j in range(i+1, len(chars)):
                    if chars[j] in string.ascii_lowercase:
                        chars[j] = 'a'
                break
    
    return ''.join(chars)

def create_user_folders(user_id: str):
    # Create user's base directory
    user_base_dir = os.path.join(f"./jsons/", user_id)
    
    # Create input and output folders within user's directory
    input_folder = os.path.join(user_base_dir, "input")
    output_folder = os.path.join(user_base_dir, "output")
    gpt_output_folder = os.path.join(user_base_dir, "gpt_output")

    os.makedirs(input_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)
    os.makedirs(gpt_output_folder, exist_ok=True)

def save_users(users: List[Dict]):
    os.makedirs(os.path.dirname(USER_FILE), exist_ok=True)
    with open(USER_FILE, 'w') as f:
        json.dump(users, f, indent=4)