from modules.config import APP_NAME
from modules.content_generator import generate_content

print(f"\n=== {APP_NAME} ===\n")

topic = input("Masukkan topik: ")

result = generate_content(topic)

print("\nHasil:")
print(result)