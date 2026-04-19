import json
import os

json_path = r'd:\Code\Books\Iran Shadow Political Court\ChatExport_2026-04-18\result.json'

def extract_text(text_data):
    if isinstance(text_data, str):
        return text_data
    if isinstance(text_data, list):
        full_text = ""
        for item in text_data:
            if isinstance(item, str):
                full_text += item
            elif isinstance(item, dict) and 'text' in item:
                full_text += item['text']
        return full_text
    return ""

try:
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    messages = data.get('messages', [])
    extracted = []
    for msg in messages:
        if msg.get('from') == 'Parnaz' and 'text' in msg:
            text = extract_text(msg['text'])
            if text.strip():
                extracted.append({
                    "id": msg.get('id'),
                    "date": msg.get('date'),
                    "text": text
                })

    output_path = r'd:\Code\Books\Iran Shadow Political Court\extracted_messages.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(extracted, f, ensure_ascii=False, indent=2)

    print(f"Extracted {len(extracted)} messages to {output_path}")

except Exception as e:
    print(f"Error: {e}")
