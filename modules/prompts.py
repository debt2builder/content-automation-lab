def get_content_prompt(topic):
    return f"""
Buatkan 10 ide konten TikTok tentang {topic}.

Balas HANYA dalam format JSON valid.

Format:

[
  {{
    "title": "judul",
    "hook": "hook",
    "content": "isi konten",
    "cta": "call to action"
  }}
]

Jangan gunakan markdown.
Jangan gunakan ```json.
Jangan beri penjelasan tambahan.
"""