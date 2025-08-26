import requests
import utility
import os
from dotenv import load_dotenv

load_dotenv()

old_url=os.getenv("old_url")
new_url=os.getenv("new_url")
name=os.getenv("name")

def copy_objects():
    
    get_resp = requests.get(old_url)
    # print(get_resp.json())
    print("Please wait for 2mins..")
    for i in get_resp.json():
        title = i.get("title")
        description = i.get("description")
        created_by = i.get("created_by")

        todo = {
            "title": title,
            "description": description,
            "completed": True,
            "created_by": created_by,
            "modify_by": name,
        }

        post_resp = requests.post(new_url, json=todo)
        data = post_resp.json()
        user_id = str(data.get("id"))
        utility.uid.append(user_id)

        with open("utility.py", "w") as f:
            f.write("uid = " + str(utility.uid) + "\n")

    print("All objects copied successfully!!!")

    ans = input("Do you want to undo this operation?(Y/N): ")
    if ans == "Y":
        for id in utility.uid:
            delete_url = f"{new_url}{id}/"
            requests.delete(delete_url, json={"created_by": name})

        print("All users deleted successfully!!!")

        with open("utility.py", "w") as f:
            f.write("uid = []\n") 


copy_objects()


