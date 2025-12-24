import json

def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            return json.load(file)
    except (FileNotFoundError):
        return []

def save_data(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)


def list_all_videos(videos):
    if not videos:
        print("No videos found.")
        return
    for index, vid in enumerate(videos, start=1):
        name = vid.get('name', '')
        duration = vid.get('time', '')
        print(f"{index}. Name: {name}, Duration: {duration}")

def add_video(videos):
    name = input("Enter video name: ").strip()
    time = input("Enter video time: ").strip()
    videos.append({'name': name, 'time': time})
    save_data(videos)


def update_video(videos):
    list_all_videos(videos)
    try:
        index = int(input("Enter the index of the video to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    if 1 <= index <= len(videos):
        current = videos[index-1]
        name = input("Enter the new video name (leave blank to keep current): ").strip()
        time = input("Enter the new video duration (leave blank to keep current): ").strip()
        if name:
            current['name'] = name
        if time:
            current['time'] = time
        save_data(videos)
    else:
        print("Wrong index selected")


def delete_video(videos):
    list_all_videos(videos)
    try:
        index = int(input("Enter the number to be deleted: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    if 1 <= index <= len(videos):
       del videos[index-1]
       save_data(videos)
    else:
        print("Wrong index selected")



def main():
    videos = load_data()
    while True:
        print("\n youtube manager")
        print("1. List all youtube videos")
        print("2. Add a new youtube video")
        print("3. update a youtube video details")
        print("4. Delete a youtube video")
        print("5. Exit")
        print(videos)
        choice = input("Enter your choice (1-5): ")
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                print("Exiting the YouTube Manager. Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()


            