import sqlite3

def get_user_info(username):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    # WARNING: Vulnerable to SQL Injection!
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    
    result = cursor.fetchone()
    conn.close()
    return result

# Example usage
user_input = input("Enter username: ")
user_data = get_user_info(user_input)
print(user_data)
