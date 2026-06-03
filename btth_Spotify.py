Playlist = ["The Weeknd - Blinding Lights", "Dua Lipa - Don't Start Now",
             "Harry Styles - Watermelon Sugar", 
            "Doja Cat - Say So", "Justin Bieber - Yummy"]

while True:
    print("----------Menu----------")
    print("1. View Playlist")
    print("2. Add Song to Playlist")
    print("3. Remove Song from Playlist")
    print("4. sort Playlist")
    print("5. Exit")
    choice = input("Please select an option: ")
    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice, please try again.")
        continue
    if choice == "1":
        for i in range(len(Playlist)):
            print(f"{i+1}. {Playlist[i]}")
    elif choice=="2":
        while True:
            print("----------Add Song to Playlist----------")
            print("1. them vao cuoi danh sach")
            print("2. them vao vi tri cu the")
            print("3. quay lai menu chinh")
            add_choice = input("Please select an option: ")
            if add_choice not in ["1", "2", "3"]:
                print("Invalid choice, please try again.")
                continue
            if add_choice =="1":
                new_song=input("Enter the name of the song to add: ")
                if new_song in Playlist:
                    print("Song already exists in the playlist.")
                    break
                else:
                    Playlist.append(new_song)
                    print("Song added to the playlist.")
            if add_choice=="2":
                new_song=input("Enter the name of the song to add: ")
                if new_song in Playlist:
                    print("Song already exists in the playlist.")
                    break
                else:
                    pos= int(input("Enter the position to add the song: "))
                    if pos<1 or pos> len(Playlist):
                        print("Invalid position, please try again.")
                        continue
                    Playlist.insert(pos-1, new_song)
                    print("Song added to the playlist.")
            if add_choice=="3":
                break
    elif choice == "3":
        while True:
            print("----------Remove Song from Playlist----------")
            print("1. xoa theo ten bai hat")
            print("2. xoa theo vi tri cu the")
            print("3. quay lai menu chinh")
            remove_choice = input("Please select an option: ")
            if remove_choice not in ["1", "2", "3"]:
                print("Invalid choice, please try again.")
                continue
            if remove_choice=="1":
                song_to_remove= input("Enter the name of the song to remove: ")
                if song_to_remove in Playlist:
                    Playlist.remove(song_to_remove)
                    print("Song removed from the playlist.")
                else:
                    print("Song not found in the playlist.")
            if remove_choice=="2":
                pos_to_remove = int(input("Enter the position of the song to remove: "))
                if pos_to_remove<1 or pos_to_remove> len(Playlist):
                    print("Invalid position, please try again.")
                    continue
                removed_song= Playlist.pop(pos_to_remove-1)
                print(f"Song '{removed_song}' removed from the playlist.")
            if remove_choice=="3":
                break
    elif choice=="4":
        print("----------Sort Playlist----------")
        print("1. sap xep theo A-Z")
        print("2. hiem thi 3 bai hat dau tien")
        sort_choice = input("Please select an option: ")
        if sort_choice not in ["1", "2"]:
            print("Invalid choice, please try again.")
            continue
        if sort_choice=="1":
            Playlist.sort()
            print("Playlist sorted in alphabetical order.")
        if sort_choice=="2":
            print("Top 3 songs in the playlist:")
            for i in range(min(3, len(Playlist))):
                print(f"{i+1}. {Playlist[i]}")
    elif choice=="5":
        print("Exiting the program. Goodbye!")
        break