class user:
    def __init__(self, username, bio, profile_picture):
        self.username = username
        self.bio = bio
        self.profile_picture = profile_picture

    def follow(self, another_user):
        return f"{self.username} follows {another_user.username}"

# creating action that every user can perform
user1 = user("keerthi","Loves coding and python implementation","kee.png")
user2 = user("vijay","Travel enthusiast","vj.png")

# accessing attributes
print(user1.username, user1.profile_picture)
print(user2.username, user2.profile_picture)

# calling methods
result = user1.follow(user2)
print(result)


