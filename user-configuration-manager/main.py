# User Configuration Manager - freeCodeCamp Python lab
# https://www.freecodecamp.org/learn/python-v9/lab-user-configuration-manager/build-a-user-configuration-manager

# TODO: paste solution here
def  add_setting(settings_dict, key_value_tupl):
    key,value = key_value_tupl
    key = key.lower()
    value = value.lower()

    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings_dict.update({key:value})
        return f"Setting '{key}' added with value '{value}' successfully!"



def update_setting(settings_dict, key_value_tupl):
    key,value = key_value_tupl

    key = key.lower()
    value = value.lower()

    if key in settings_dict:
        settings_dict[key] = value
        
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings_dict, key):
    key = key.lower()
    if key in settings_dict:
        settings_dict.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"
 
def view_settings(settings_dict):
    view_str = ""
    if not settings_dict:
        return "No settings available."
    else:
        for i in settings_dict.items():
       
            key,value=i
            key = key.capitalize()
            view_str = view_str+ f"{key}: {value}\n"
         

        return f"Current User Settings:\n{view_str}"

test_settings = {
    "theme":"dark",
    "Notifications":"enabled",
    "Volume":"High"
}    


print(update_setting({'theme': 'light', 'language': 'English'}, ('theme', 'dark')))
