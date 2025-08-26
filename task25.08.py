import requests


def func():

    old_url = "http://192.168.1.27:8000/api/todos/"
    new_url = "http://192.168.1.27:8000/api/new-todos/"

    get_resp = requests.get(old_url)
    print(get_resp.json())

    name=input("Enter name(Modified by): ")
    for i in get_resp.json():
        title = i.get("title")
        description = i.get("description")
        created_by = i.get("created_by")
        todo={
            "title": title,
            "description": description,
            "completed": True,
            "created_by": created_by,
            "modify_by": name
        }
        post_resp = requests.post(new_url, json=todo)

        new_get_resp = requests.get(new_url)

        print("All objects copied successfully!!")
        print(new_get_resp.json())


func()



