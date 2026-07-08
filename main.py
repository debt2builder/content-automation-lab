import json

from modules.config import APP_NAME
from modules.content_generator import generate_content
from modules.file_manager import save_json

print(f"\n=== {APP_NAME} ===\n")

topic = input("Masukkan topik: ")

result = generate_content(topic)

try:

    data = json.loads(result)

    save_json(
        data,
        "outputs/content.json"
    )

    print("\n✅ Content berhasil disimpan")
    print("📁 outputs/content.json")

    print(f"📊 Total konten: {len(data)}")

except Exception as e:

    print("\n❌ Gagal parsing JSON")
    print(e)

    print("\nOutput asli:")
    print(result)