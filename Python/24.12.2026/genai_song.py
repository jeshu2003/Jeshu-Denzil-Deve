import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "Song_AI"
)

if conn.is_connected():
    print("Database connected")

cursor = conn.cursor()

print("Welcome to Song AI Assistant")
print("1. Happy")
print("2. Sad")
print("3. Bored")

mood_choice = input("What mood?: ").lower()

mood_map = {
    "1":"Happy",
    "2":"Sad",
    "3":"Bored",
    "happy":"Happy",
    "sad":"Sad",
    "bored":"Bored"
}

mood = mood_map.get(mood_choice)

if mood:
    query = """
    select song_name,mood
    from songs
    where mood = %s
    """
    cursor.execute(query,(mood,))
    res = cursor.fetchall()
    print("\n My Recommendations:")
    for song in res:
        print(f"🎵 {song[0]} - ({song[1]})") # type: ignore

else:
    print("Any mood")

cursor.close()
conn.close()