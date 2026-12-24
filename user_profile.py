# user_profile.py - User profile feature (Student A)

def get_user_profile(username, full_name, role="member"):
    """Return a user's profile as a dictionary."""
    if not username:
        raise ValueError("username is required")
    return {"username": username, "full_name": full_name, "role": role}

def format_profile(profile):
    """Format a profile for display."""
    return f"{profile['full_name']} (@{profile['username']}) - {profile['role']}"

if __name__ == "__main__":
    print(format_profile(get_user_profile("student-a", "Student A")))
