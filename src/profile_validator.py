# Profile with notifications set
agent = {
    "id": 1,
    "username":'agent@1',
    "settings":{
        "notifications": True
    }
}

supervisor = {
    "id": 2,
    "username":"supervisor@1"
}

admin = {
    "id": 3,
    "username":"admin@1",
    "settings":{
        
    }
}

def is_notified(user):
    # get the settings dictionary, None if it is missing
    settings = user.get("settings")
    # no settings or empty settings means not notified
    if not settings:
        return False
    # notifications if it exists, else False
    return settings.get("notifications", False)


for user in [agent, supervisor, admin]:
    print(user["username"], is_notified(user))
   