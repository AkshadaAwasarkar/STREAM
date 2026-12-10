import os

# Read the current .env file
env_path = os.path.join(os.path.dirname(__file__), '.env')
with open(env_path, 'r') as f:
    lines = f.readlines()

# Update the DATABASE_URL line
new_lines = []
for line in lines:
    if line.startswith('DATABASE_URL='):
        # URL-encode the @ symbol in the password
        new_lines.append('DATABASE_URL=postgresql+asyncpg://postgres:akshada%402004@localhost/stream_career_db\n')
        print("Updated DATABASE_URL with URL-encoded password")
    else:
        new_lines.append(line)

# Write back to .env file
with open(env_path, 'w') as f:
    f.writelines(new_lines)

print("✅ .env file updated successfully!")
print("New DATABASE_URL: postgresql+asyncpg://postgres:akshada%402004@localhost/stream_career_db")
