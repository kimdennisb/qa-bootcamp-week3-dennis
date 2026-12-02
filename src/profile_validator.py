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
 # get the settings dictionary
 settings = user.get("settings")
 # if it is not avalibale return it
 if not settings:
   return False
 #get the notifications variable if it exists else False
 notifications = settings.get("notifications")
 return notifications if notifications is not None else False


print(is_notified(agent))
print(is_notified(supervisor)) 
print(is_notified(admin))
   